#!/bin/bash
# Clones the repos in data/screened.tsv and runs Designite on them (run on Windows, e.g. in Git Bash).
# Each repo is cloned into repos/<owner>_<repo>/, unless it is already there, and checked out at its commit in
# data/subjects.csv. A repo that is not in data/subjects.csv is analyzed at its latest tag (without tags: the latest
# commit), which is then recorded there. To analyze a newer version, delete its row and its folder in repos/.
# Designite can't read .slnx files: for "slnx-only" repos a classic .sln with the same C# projects is generated
# next to the .slnx (and found there by llm_analyze.py as well).
# Needs:   tools/designite/DesigniteConsole.dll, the .NET SDK 9.0.200 or later (for .slnx)
# Usage:   bash scripts/analyze.sh                        all repos
#          bash scripts/analyze.sh owner/repo [...]       only the given repos
# Output:  data/subjects.csv                  (repo, url, tag, commit) = exactly which version of each repo was analyzed
#          output/designite/<owner>_<repo>/   Designite results per repo
#          output/designite/logs/             restore and Designite console output per repo

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SCREENED="$ROOT/data/screened.tsv"
SUBJECTS="$ROOT/data/subjects.csv"
REPOS="$ROOT/repos"
DESIGNITE_DIR="$ROOT/tools/designite"
OUT="$ROOT/output/designite"
RESTORE=true   # run "dotnet restore" first; Designite can't load projects whose dependencies aren't restored

export GIT_TERMINAL_PROMPT=0   # never wait for a password
export GIT_LFS_SKIP_SMUDGE=1   # don't download Git LFS files

# Designite is a Windows program: give it Windows paths (C:\...) when running in Git Bash
winpath() { if command -v cygpath >/dev/null; then cygpath -w "$1"; else echo "$1"; fi; }

# closest <dir> <pattern>: the matching file closest to the repo root
closest() {
  find "$1" -name "$2" -not -path '*/.git/*' | awk -F/ '{ print NF "\t" $0 }' | sort -n | head -1 | cut -f2-
}

# make_sln <slnx>: writes <name>.sln next to <name>.slnx with the same C# projects (those that exist)
make_sln() {
  local name; name=$(basename "$1" .slnx)
  (cd "$(dirname "$1")" &&
   dotnet new sln -n "$name" --format sln --force >/dev/null &&
   dotnet sln "$name.slnx" list | tr -d '\r' | tr '\\' '/' | grep '\.csproj$' | while read -r p; do
     [ -f "$p" ] && { dotnet sln "$name.sln" add --in-root "$p" >/dev/null || exit 1; }
   done)
}

# sln_projects <sln> <existing|missing>: the .csproj paths the .sln lists that exist / don't exist in the repo
sln_projects() {
  local dir; dir=$(dirname "$1")
  tr -d '\r' < "$1" | grep -oE '"[^"]+\.csproj"' | tr -d '"' | tr '\\' '/' | while read -r p; do
    if [ -f "$dir/$p" ]; then [ "$2" = existing ] && echo "$p"; else [ "$2" = missing ] && echo "$p"; fi
  done
}

# restore <sln>: runs dotnet restore. It fails for a .sln that lists projects missing from the repo, without restoring
# any: the existing ones are then restored one by one
restore() {
  [ -n "$(sln_projects "$1" missing)" ] || { dotnet restore "$(winpath "$1")" </dev/null; return; }
  local p failed=0
  while read -r p; do
    dotnet restore "$(winpath "$(dirname "$1")/$p")" </dev/null || failed=1
  done < <(sln_projects "$1" existing)
  return $failed
}

# designite <sln> <name>: runs Designite into output/designite/<name>/. Fails unless Designite finished
# ("Processing complete") without an exception, was not stopped by the free edition's size limit, found classes
# and analyzed every project of the .sln that exists: otherwise it can end with no, empty or partial results and
# still exit 0
designite() {
  local log="$OUT/logs/$2-designite.log"
  rm -rf "$OUT/$2" && mkdir -p "$OUT/$2"
  (cd "$DESIGNITE_DIR" && dotnet ./DesigniteConsole.dll -i "$(winpath "$1")" -o "$(winpath "$OUT/$2")") \
    > "$log" 2>&1 </dev/null \
    && grep -q "Processing complete" "$log" \
    && ! grep -qE "Exception occurred|trial version allows" "$log" \
    && ! grep -qE "Total classes: 0([^0-9]|$)" "$log" \
    || return 1

  # "Analysis could not be completed for one or more projects" is harmless only for projects missing from the repo
  local expected analyzed
  expected=$(sln_projects "$1" existing | wc -l | tr -d ' ')
  analyzed=$(sed -n 2p "$OUT/$2/Designite_AnalysisSummary.csv" 2>/dev/null | cut -d, -f1 | tr -d ' \r')
  if [ "${analyzed:-0}" -lt "$expected" ]; then
    echo "    only ${analyzed:-0} of $expected projects analyzed"
    return 1
  fi
}

[ -f "$SCREENED" ] || { echo "Missing data/screened.tsv - run scripts/screen.sh first."; exit 1; }
[ -f "$DESIGNITE_DIR/DesigniteConsole.dll" ] || { echo "Missing tools/designite/DesigniteConsole.dll - put Designite there."; exit 1; }
mkdir -p "$REPOS" "$OUT/logs"

# tr: ignore Windows line endings (a checkout with core.autocrlf turns "sln" into "sln\r")
ALL=$(tail -n +2 "$SCREENED" | tr -d '\r' | awk -F'\t' '$5 == "sln" || $5 == "slnx-only" { print $1 }')
[ -n "$ALL" ] || { echo "No repos with a .sln or .slnx in data/screened.tsv."; exit 1; }

# repos given on the command line must be in data/screened.tsv
for r in "$@"; do
  printf '%s\n' "$ALL" | grep -qxF "$r" || echo "$r: not in data/screened.tsv, skipped"
done

[ -f "$SUBJECTS" ] || echo "repo,url,tag,commit" > "$SUBJECTS"

printf '%s\n' "$ALL" | while read -r repo; do
  # no repos given: run all; otherwise only the given ones
  [ $# -eq 0 ] || printf '%s\n' "$@" | grep -qxF "$repo" || continue
  url="https://github.com/$repo"
  name="${repo//\//_}"
  dir="$REPOS/$name"
  echo "$repo"

  # 1) clone, and check out the commit in data/subjects.csv; a new repo stays at its latest tag, which is recorded
  if [ ! -d "$dir/.git" ]; then
    git clone -q "$url.git" "$dir" </dev/null || { echo "    clone failed, skipped"; rm -rf "$dir"; continue; }
    latest=$(git -C "$dir" tag --sort=-creatordate | head -1)
    [ -n "$latest" ] && git -C "$dir" -c advice.detachedHead=false checkout -q "$latest"
  fi
  commit=$(tr -d '\r' < "$SUBJECTS" | awk -F, -v r="$repo" '$1 == r { print $4 }')
  if [ -n "$commit" ]; then
    git -C "$dir" -c advice.detachedHead=false checkout -q "$commit" \
      || { echo "    could not check out $commit from data/subjects.csv, skipped"; continue; }
  fi
  tag=$(git -C "$dir" describe --tags --exact-match 2>/dev/null)
  if [ -z "$commit" ]; then
    commit=$(git -C "$dir" rev-parse HEAD)
    echo "$repo,$url,$tag,$commit" >> "$SUBJECTS"
  fi
  echo "    ${tag:-no tag} @ $commit"

  # 2) no .sln in the repo: generate one from the .slnx closest to the repo root
  if [ -z "$(git -C "$dir" ls-files '*.sln')" ]; then
    slnx=$(closest "$dir" '*.slnx')
    [ -n "$slnx" ] || { echo "    no .sln or .slnx found, skipped"; continue; }
    make_sln "$slnx" > "$OUT/logs/$name-sln.log" 2>&1 </dev/null \
      || { echo "    could not generate a .sln from ${slnx#$dir/} (see output/designite/logs/$name-sln.log), skipped"; continue; }
    echo "    generated .sln from ${slnx#$dir/}"
  fi

  # 3) the .sln closest to the repo root (if there are several)
  sln=$(closest "$dir" '*.sln')
  [ -n "$sln" ] || { echo "    no .sln found, skipped"; continue; }
  echo "    ${sln#$dir/}"
  missing=$(sln_projects "$sln" missing)
  [ -z "$missing" ] || echo "    warning: the .sln lists projects missing from the repo (not analyzed):" $missing

  # 4) restore and run Designite
  if $RESTORE; then
    restore "$sln" > "$OUT/logs/$name-restore.log" 2>&1 \
      || echo "    restore failed (see output/designite/logs/$name-restore.log)"
  fi

  if designite "$sln" "$name"; then
    echo "    done -> output/designite/$name/"
  elif $RESTORE; then
    # some repos make Designite crash once restored: remove the restore output (obj/ folders) and retry without it
    echo "    Designite failed after restore, retrying without restore"
    mv "$OUT/logs/$name-designite.log" "$OUT/logs/$name-designite-restored.log"
    git -C "$dir" clean -fdxq -e '*.sln'   # keep a generated .sln
    if designite "$sln" "$name"; then
      echo "    done (without restore) -> output/designite/$name/"
    else
      # no results folder: later steps must not take a failed run for a repo without smells
      rm -rf "$OUT/$name"
      echo "    Designite failed (see output/designite/logs/$name-designite.log)"
    fi
  else
    rm -rf "$OUT/$name"
    echo "    Designite failed (see output/designite/logs/$name-designite.log)"
  fi
done

echo
echo "Cloned repos: repos/    List: data/subjects.csv    Designite results: output/designite/"
