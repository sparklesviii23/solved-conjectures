"""Select held-out finalists and summarize empirical contact floors."""
import argparse
from collections import defaultdict
import csv
import gzip
import math
from pathlib import Path


METRICS = {
    'visibility': 'stderr',
    'derivative_visibility': 'derivative_stderr',
    'log_z_at_target': 'log_z_stderr',
    'log_z_at_old_target': 'old_log_z_stderr',
    'target_score': 'target_score_stderr',
}


def read_rows(path):
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'rt') as file:
        return list(csv.DictReader(file))


def floors(rows, finalists=1):
    groups = defaultdict(list)
    by_contact = defaultdict(list)
    for row in rows:
        method, law = row['method'], row['law']
        for metric in METRICS:
            if not math.isfinite(float(row[metric])):
                continue
            region = 'archive' if row['group'] in ('archived', 'benchmark') else 'adversarial'
            keys = (row['d'], method, row['parameter'], metric)
            for scope in ('all', region):
                groups[(scope, law)+keys].append(row)
                by_contact[(scope, 'best', *keys, row['name'])].append(row)
    for key, candidates in by_contact.items():
        groups[key[:-1]].append(max(candidates, key=lambda row: float(row[key[-2]])))
    for key in sorted(groups, key=lambda k: (*k[:4], int(k[4]), k[5])):
        group = groups[key]
        index = key[-1]
        ordered = sorted(group, key=lambda row: (float(row[index]), row['name']))
        if finalists != 1 and index == 'visibility' and all(row['stderr'] == '0' for row in ordered):
            continue
        for row in ordered[:finalists]:
            yield key, row


def select(input_path, output_path):
    names = sorted({row['name'] for _, row in floors(read_rows(input_path), 3)})
    output_path.write_text(''.join(name+'\n' for name in names))


def write_table(input_path, output_path):
    rows = read_rows(input_path)
    with output_path.open('w') as out:
        print('scope,selection,dimension,method,parameter,metric,name,law,estimate,stderr,target_v', file=out)
        for key, row in floors(rows):
            metric = key[-1]
            target = row['old_target_v'] if metric == 'log_z_at_old_target' else row['target_v']
            if metric in ('visibility', 'derivative_visibility'):
                target = ''
            print(*key, row['name'], row['law'], row[metric], row[METRICS[metric]], target, sep=',', file=out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['select', 'table'])
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.action == 'select':
        select(args.input, args.output)
    else:
        write_table(args.input, args.output)


if __name__ == '__main__':
    main()
