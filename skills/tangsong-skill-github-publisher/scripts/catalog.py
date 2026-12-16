#!/usr/bin/env python3
"""Local-only helpers for a public-sharing catalog and reusable Feishu header."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET


def header_from_fetch(response):
    doc = response['data']['document']
    root = ET.fromstring('<root>' + doc['content'] + '</root>')
    for child in list(root):
        if child.tag == 'title':
            root.remove(child)
    for element in root.iter():
        element.attrib.pop('id', None)
    return ''.join(ET.tostring(el, encoding='unicode') for el in root), doc.get('revision_id')


def upsert(catalog, record):
    if not isinstance(record.get('id'), str) or not record['id'].strip():
        raise ValueError('Record needs a stable, nonempty id.')
    if any(k.lower() in {'access_token','refresh_token','app_secret','device_code','password'} for k in record):
        raise ValueError('Credentials do not belong in a publication catalog.')
    result = dict(catalog)
    records = [dict(r) for r in catalog.get('resources', [])]
    matches = [i for i,r in enumerate(records) if r['id'] == record['id']]
    if len(matches) > 1:
        raise ValueError('Existing duplicate id; reconcile before updating.')
    if matches:
        records[matches[0]].update(record)
    else:
        records.append(dict(record))
    result['resources'] = records
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    h = sub.add_parser('header')
    h.add_argument('--fetch-json', required=True)
    h.add_argument('--output', required=True)
    u = sub.add_parser('upsert')
    u.add_argument('--catalog', required=True)
    u.add_argument('--record', required=True)
    args = p.parse_args()
    if args.command == 'header':
        text,revision = header_from_fetch(json.loads(Path(args.fetch_json).read_text()))
        Path(args.output).write_text(text)
        print(json.dumps({'header_revision':revision,'output':args.output},ensure_ascii=False))
    else:
        target = Path(args.catalog)
        current = json.loads(target.read_text()) if target.exists() else {'resources':[]}
        result = upsert(current,json.loads(Path(args.record).read_text()))
        target.parent.mkdir(parents=True,exist_ok=True)
        temp = target.with_suffix(target.suffix+'.tmp')
        temp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        temp.replace(target)
        print(json.dumps({'records':len(result['resources']),'catalog':args.catalog},ensure_ascii=False))


if __name__ == '__main__':
    main()
