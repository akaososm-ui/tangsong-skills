#!/usr/bin/env python3
"""Prepare a new static photo-tree directory; no deployment or camera access."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile


def prepare(source, photos, output, repeat=1, model=None):
    source, output = Path(source).resolve(), Path(output).resolve()
    photos = [Path(p).resolve() for p in photos]
    model = Path(model).resolve() if model else None
    if not 1 <= repeat <= 120 or not photos or len(photos) * repeat > 120:
        raise ValueError('Photo count × repeat must be between 1 and 120.')
    if output.exists():
        raise ValueError('Output already exists; choose a new directory.')
    if source == output or source in output.parents or output in source.parents:
        raise ValueError('Source and output must be separate, non-nested directories.')
    for name in ('index.html', 'LICENSE', 'js/gestures.js', 'js/main.js', 'css/style.css'):
        if not (source / name).is_file():
            raise ValueError(f'Missing upstream file: {name}; inspect the repository version.')
    for p in photos:
        if not p.is_file() or p.suffix.lower() not in ('.jpg', '.jpeg', '.png', '.webp'):
            raise ValueError('Provide existing JPEG, PNG or WebP photos.')
    if model and (not model.is_file() or model.stat().st_size < 1_000_000):
        raise ValueError('Model missing or implausibly small; verify its download.')
    gestures = (source / 'js/gestures.js').read_text()
    if 'export function processGestures(result)' not in gestures:
        old = 'function processGestures(result)'
        if old not in gestures:
            raise ValueError('Gesture implementation changed; inspect before adapting.')
        gestures = gestures.replace(old, 'export ' + old, 1)
    if model is None and './models/hand_landmarker.task' in gestures:
        raise ValueError('Source references a local model; provide --model with that file.')
    main = (source / 'js/main.js').read_text()
    marker = 'function updateRotation(dt) {'
    if marker not in main:
        raise ValueError('Rotation implementation changed; inspect before adapting.')
    # Add a harmless early return if not already present near the function entry.
    entry = main.split(marker, 1)[1][:260]
    if "if (STATE.mode === 'FOCUS') return;" not in entry:
        main = main.replace(marker, marker + "\n    // Keep focused photos stable in world space.\n    if (STATE.mode === 'FOCUS') return;", 1)
    if model:
        old = 'https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task'
        if old not in gestures and './models/hand_landmarker.task' not in gestures:
            raise ValueError('Model URL changed; inspect before adapting.')
        gestures = gestures.replace(old, './models/hand_landmarker.task')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='photo-tree-', dir=output.parent) as staging:
        stage = Path(staging) / 'site'
        stage.mkdir()
        for name in ('css', 'js', 'assets'):
            if (source / name).is_dir():
                shutil.copytree(source / name, stage / name)
        for name in ('index.html', 'LICENSE'):
            shutil.copy2(source / name, stage / name)
        (stage / 'js/gestures.js').write_text(gestures)
        (stage / 'js/main.js').write_text(main)
        index = (stage / 'index.html').read_text()
        for old, new in [('Grand Luxury Tree · 手势控制 3D 圣诞树', '我的圣诞记忆 · 手势圣诞树'), ('Select Folder', '选择文件夹'), ('Select Files', '添加照片'), ('Save Image', '保存画面'), ('>Controls<', '>操作说明<'), ('Loading Memories', '点亮圣诞记忆')]:
            index = index.replace(old, new)
        index = '\n'.join(line for line in index.split('\n') if 'og:url' not in line and 'og:image' not in line)
        (stage / 'index.html').write_text(index)
        image_dir = stage / 'images'
        image_dir.mkdir()
        names = []
        for i, photo in enumerate(photos, 1):
            name = f'memory-{i:02d}{photo.suffix.lower()}'
            shutil.copyfile(photo, image_dir / name)
            names.extend([name] * repeat)
        (image_dir / 'manifest.json').write_text(json.dumps(names, ensure_ascii=False))
        if model:
            (stage / 'models').mkdir()
            shutil.copyfile(model, stage / 'models/hand_landmarker.task')
        (stage / '整理说明.txt').write_text('此为开源项目，由唐宋整理，更多AI应用学习与合作联系微信tangsong0099。\n原项目：https://github.com/Timo8848/gesture-Christmas_tree-3d_with_photo\n原作者声明与许可见 LICENSE。\n')
        # Never replace an existing output, even if it appeared after validation.
        if output.exists():
            raise ValueError('Output appeared during preparation; choose another directory.')
        stage.rename(output)
    return {'output': str(output), 'photo_count': len(names), 'model_local': bool(model), 'deployed': False}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', required=True)
    p.add_argument('--photo', action='append', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--repeat', type=int, default=1)
    p.add_argument('--model')
    args = p.parse_args()
    try:
        print(json.dumps(prepare(args.source, args.photo, args.output, args.repeat, args.model), ensure_ascii=False))
    except (ValueError, OSError) as exc:
        p.exit(1, f'Cannot prepare sample: {exc}\n')


if __name__ == '__main__':
    main()
