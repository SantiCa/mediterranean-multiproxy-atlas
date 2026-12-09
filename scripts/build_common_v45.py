"""Append published RAT speleothem isotopes and magnesium/calcium ratios."""
import argparse

import build_common_v19 as pipeline

ROOT = pipeline.ROOT
BASE = ROOT / 'data/processed/atlas-v44.json'
CONTRACT = ROOT / 'scripts/importers/common_v45_sources.json'
RAW = ROOT / 'data/interim/common_v45'


def published_age(header):
    """Use RAT's published modeled point ages in ka BP without recalculation."""
    if header.count('Age dated [ka BP]') == 1:
        return header.index('Age dated [ka BP]'), 'identity: published modeled age in ka BP', float
    return None


def build(fetch=False):
    pipeline.curator.FAMILIES.update(cave_isotope='Isótopos estables',
                                     cave_mgca='Geoquímica elemental')
    return pipeline.build(fetch, baseline=BASE, contract_path=CONTRACT,
                          raw_dir=RAW, version=45, release_date='2026-12-09',
                          age_rule=published_age)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    build(parser.parse_args().fetch)
