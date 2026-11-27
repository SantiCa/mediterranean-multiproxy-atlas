"""Append published dinoflagellate counts from Lake Vouliagmeni."""
import argparse

import build_common_v19 as pipeline

ROOT = pipeline.ROOT
BASE = ROOT / 'data/processed/atlas-v41.json'
CONTRACT = ROOT / 'scripts/importers/common_v42_sources.json'
RAW = ROOT / 'data/interim/common_v42'


def build(fetch=False):
    pipeline.curator.FAMILIES['aquatic_palynomorphs'] = 'Micropaleontología'
    return pipeline.build(fetch, baseline=BASE, contract_path=CONTRACT,
                          raw_dir=RAW, version=42, release_date='2026-11-27')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    build(parser.parse_args().fetch)
