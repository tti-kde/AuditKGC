#!/usr/bin/env bash
# Download the three benchmarks from their upstream repositories into data/.
#
# Nothing under data/ is redistributed by this repository. Every file is
# fetched from a pinned upstream commit and checked against the MD5 of the
# copy used in the paper, so a changed upstream file fails loudly instead of
# silently changing the results.
#
# Usage:
#   bash scripts/download_data.sh            # all datasets
#   bash scripts/download_data.sh wn18rr     # one of: wn18rr umls yago3-10
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DATA="$ROOT/data"

RAW=https://raw.githubusercontent.com
SIMKGC=$RAW/intfloat/SimKGC/97cc43e488f19ca5b0f6fbf60ffefd2ee56c0693
KGBERT=$RAW/yao8839836/kg-bert/f3f260309c5e2986467a66e0e68fa7f53b1a150e
KGFIT=$RAW/pat-jj/KG-FIT/727133ef593870a93f3cf6960c009b7399c11ea9
CONVE=https://github.com/TimDettmers/ConvE/raw/f3c0eb286025410fa5b4c04696c918264163d0ca

fetch() { # fetch <url> <dest> <md5>
  local url="$1" dest="$2" md5="$3"
  if [ -f "$dest" ] && [ "$(md5sum < "$dest" | cut -c1-32)" = "$md5" ]; then
    echo "  ok (cached)  ${dest#"$ROOT"/}"
    return
  fi
  curl -fsSL -o "$dest" "$url"
  check "$dest" "$md5"
}

check() { # check <file> <md5>
  local got
  got="$(md5sum < "$1" | cut -c1-32)"
  if [ "$got" != "$2" ]; then
    echo "MD5 mismatch for ${1#"$ROOT"/}: expected $2, got $got" >&2
    echo "The upstream file differs from the one used in the paper." >&2
    exit 1
  fi
  echo "  ok           ${1#"$ROOT"/}"
}

wn18rr() {
  # Splits of Dettmers et al. (2018) and WordNet glosses, as distributed with SimKGC.
  local d="$DATA/wn18rr"; mkdir -p "$d"
  fetch "$SIMKGC/data/WN18RR/train.txt" "$d/train.txt" 35e81af3ae233327c52a87f23b30ad3c
  fetch "$SIMKGC/data/WN18RR/valid.txt" "$d/valid.txt" 74a2ee9eca9a8d31f1a7d4d95b5e0887
  fetch "$SIMKGC/data/WN18RR/test.txt"  "$d/test.txt"  2b45ba1ba436b9d4ff27f1d3511224c9
  fetch "$SIMKGC/data/WN18RR/wordnet-mlj12-definitions.txt" \
        "$d/wordnet-mlj12-definitions.txt" f82b0365c8dd6859e61f998aca0a6452
}

umls() {
  # Splits and entity text as distributed with KG-BERT (dev.tsv is the validation split).
  local d="$DATA/umls"; mkdir -p "$d"
  fetch "$KGBERT/data/umls/train.tsv" "$d/train.txt" 0beae7304448af74fae9c2f5e510c45d
  fetch "$KGBERT/data/umls/dev.tsv"   "$d/valid.txt" 288e273e6e0b51e07f4beacf096fe953
  fetch "$KGBERT/data/umls/test.tsv"  "$d/test.txt"  e179c95c129ee4f188846322b57d4298
  fetch "$KGBERT/data/umls/entities.txt"       "$d/entities.txt"       89bd5a2d466e695e209280044941d177
  fetch "$KGBERT/data/umls/entity2text.txt"    "$d/entity2text.txt"    6e2eaddb0fd33a5611901853a0ee760f
  fetch "$KGBERT/data/umls/entity2textlong.txt" "$d/entity2textlong.txt" 96bae007f49c8cd83981ce163a2f3d24
}

yago3_10() {
  # Splits of Dettmers et al. (2018); LLM-generated entity descriptions from KG-FIT.
  local d="$DATA/yago3-10" tmp; mkdir -p "$d"
  if ! { [ -f "$d/train.txt" ] && [ "$(md5sum < "$d/train.txt" | cut -c1-32)" = a9da8f583ec3920570eeccf07199229a ]; }; then
    tmp="$(mktemp -d)"
    curl -fsSL -o "$tmp/YAGO3-10.tar.gz" "$CONVE/YAGO3-10.tar.gz"
    tar -xzf "$tmp/YAGO3-10.tar.gz" -C "$tmp"
    mv "$tmp/train.txt" "$tmp/valid.txt" "$tmp/test.txt" "$d/"
    rm -rf "$tmp"
  fi
  check "$d/train.txt" a9da8f583ec3920570eeccf07199229a
  check "$d/valid.txt" 2d679a906f2b1ac29d74d5c948c1ad09
  check "$d/test.txt"  14bf97890b2fee774dbce5f326acd189
  fetch "$KGFIT/processed_data/YAGO3-10/entity_info.json" \
        "$d/entity_info.json" 6b52fff35caecad7f7e3984db61eb604
}

targets=("${@:-wn18rr umls yago3-10}")
for t in ${targets[*]}; do
  echo "[$t]"
  case "$t" in
    wn18rr) wn18rr ;;
    umls) umls ;;
    yago3-10) yago3_10 ;;
    *) echo "Unknown dataset: $t (expected wn18rr, umls or yago3-10)" >&2; exit 2 ;;
  esac
done
echo "Done. See DATA.md for provenance and licences."
