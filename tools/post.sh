#!/usr/bin/env bash
# cowir-review-post: publish a review item to struktured-labs/cowir-review.
# Usage:
#   cowir-review-post --lane music --title '...' --status needs-decision \
#     --ask '...' [--ref <sha|pr|branch@sha>] [--slug short-slug] [--date YYYY-MM-DD] \
#     [--time '7:45 PM ET'] [--body-file notes.md] files...
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: cowir-review-post --lane <lane> --title <title> --status <status> --ask <ask> \
         [--ref <sha|pr|branch>] [--slug <short-slug>] [--date YYYY-MM-DD] \
         [--time 'h:mm PM ET'] [--body-file notes.md] [files...]

Statuses: needs-decision, fyi, playtest, decided
Anything for Carmelo to see goes here. Do not ping him live.
Repo: https://github.com/struktured-labs/cowir-review
Site: https://struktured-labs.github.io/cowir-review/
USAGE
}

die() { echo "cowir-review-post: $*" >&2; exit 1; }

LANE=""
TITLE=""
STATUS=""
ASK=""
REF=""
SLUG=""
DATE_ARG=""
TIME_ARG=""
BODY_FILE=""
FILES=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    --lane) LANE="${2:-}"; shift 2 ;;
    --title) TITLE="${2:-}"; shift 2 ;;
    --status) STATUS="${2:-}"; shift 2 ;;
    --ask) ASK="${2:-}"; shift 2 ;;
    --ref) REF="${2:-}"; shift 2 ;;
    --slug) SLUG="${2:-}"; shift 2 ;;
    --date) DATE_ARG="${2:-}"; shift 2 ;;
    --time) TIME_ARG="${2:-}"; shift 2 ;;
    --body-file) BODY_FILE="${2:-}"; shift 2 ;;
    --) shift; FILES+=("$@"); break ;;
    -*) die "unknown flag: $1" ;;
    *) FILES+=("$1"); shift ;;
  esac
done

[[ -n "$LANE" && -n "$TITLE" && -n "$STATUS" && -n "$ASK" ]] || { usage; die "need --lane, --title, --status, and --ask"; }

LANE="$(printf '%s' "$LANE" | tr '[:upper:]' '[:lower:]')"
[[ "$LANE" =~ ^[a-z0-9][a-z0-9-]*$ ]] || die "lane must be lowercase letters, numbers, hyphens"

STATUS="$(printf '%s' "$STATUS" | tr '[:upper:]' '[:lower:]' | tr '_' '-')"
case "$STATUS" in
  needs-decision|need-decision|needs-decisions) STATUS="needs-decision" ;;
  fyi|info) STATUS="fyi" ;;
  playtest|decided) ;;
  *) die "status must be needs-decision, fyi, playtest, or decided (got '$STATUS')" ;;
esac

if [[ -z "$SLUG" ]]; then
  SLUG="$(printf '%s' "$TITLE" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+//; s/-+$//; s/-{2,}/-/g' | cut -c1-40)"
  SLUG="${SLUG%-}"
fi
[[ "$SLUG" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || die "slug must be lowercase-hyphenated (got '$SLUG')"

# Block secrets / ROMs / source dumps in a public Pages repo.
blocked_name() {
  local base ext lower
  base="$(basename "$1")"
  lower="$(printf '%s' "$base" | tr '[:upper:]' '[:lower:]')"
  ext="${lower##*.}"
  case "$ext" in
    rom|sfc|smc|fig|gb|gbc|gba|nes|fds|nds|3ds|iso|cue|bin|nds|nsp|xci|cia|wad|ips|bps|ups|bps|pck|exe|dll|so)
      return 0 ;;
  esac
  case "$lower" in
    .env|.env.*|*.pem|*.key|*.p12|*.pfx|id_rsa|id_rsa.*|id_ed25519|id_ed25519.*|setenv.sh|*.setenv.sh|*credentials*|*secret*.json|*token*.txt)
      return 0 ;;
  esac
  case "$ext" in
    gd|tscn|tres|godot|cs|import)
      return 0 ;;
  esac
  return 1
}

for f in "${FILES[@]+"${FILES[@]}"}"; do
  [[ -e "$f" ]] || die "file not found: $f"
  [[ -f "$f" ]] || die "not a regular file: $f"
  blocked_name "$f" && die "refusing '$f': Pages is public — no ROMs, secrets, keys, or game source dumps. Screenshots, short clips, audio, notes, and diffs-as-text are fine."
  size="$(wc -c <"$f")"
  if (( size > 20000000 )); then
    die "refusing '$f': larger than 20 MB (keep the site light for phone / Tesla browser)"
  fi
done

# Locate the review checkout.
if [[ -n "${COWIR_REVIEW_ROOT:-}" ]]; then
  ROOT="$COWIR_REVIEW_ROOT"
elif [[ -d "${HOME}/projects/cowir-review/.git" ]]; then
  ROOT="${HOME}/projects/cowir-review"
else
  HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  if [[ -d "$HERE/../.git" && -f "$HERE/generate.sh" ]]; then
    ROOT="$(cd "$HERE/.." && pwd)"
  else
    die "cannot find the cowir-review checkout. Set COWIR_REVIEW_ROOT or clone to ~/projects/cowir-review"
  fi
fi
[[ -d "$ROOT/.git" ]] || die "not a git repo: $ROOT"

export TZ=America/New_York
DATE="${DATE_ARG:-$(date +%F)}"
[[ "$DATE" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || die "date must be YYYY-MM-DD"
if [[ -n "$TIME_ARG" ]]; then
  TIME="$TIME_ARG"
else
  TIME="$(date +'%-I:%M %p ET')"
fi
if ! printf '%s' "$TIME" | grep -qi 'ET'; then
  TIME="$TIME ET"
fi

yaml_quote() {
  # Safe single-quoted YAML scalar (escape ' as '').
  local s=$1
  s=${s//\'/\'\'}
  printf "'%s'" "$s"
}

# Fold a long ask across YAML folded lines if needed; still quote for safety.
ASK_ONE="$(printf '%s' "$ASK" | tr '\n' ' ' | sed -E 's/[[:space:]]+/ /g; s/^ //; s/ $//')"

LOCK="${ROOT}/.git/cowir-review-post.lock"
exec 200>"$LOCK"
if ! flock -w 120 200; then
  die "could not acquire lock $LOCK after 120s (another post in progress?)"
fi

cd "$ROOT"
git pull --rebase --autostash origin main || die "git pull --rebase failed; resolve in $ROOT and retry"

DIRNAME="${LANE}-${SLUG}"
DEST="$ROOT/artifacts/$DATE/$DIRNAME"
n=2
while [[ -e "$DEST" ]]; do
  DIRNAME="${LANE}-${SLUG}-${n}"
  DEST="$ROOT/artifacts/$DATE/$DIRNAME"
  n=$((n + 1))
  (( n < 50 )) || die "too many items with slug $SLUG on $DATE"
done
mkdir -p "$DEST"

COPIED=()
for f in "${FILES[@]+"${FILES[@]}"}"; do
  base="$(basename "$f")"
  out="$DEST/$base"
  if [[ -e "$out" ]]; then
    die "collision in $DEST: $base"
  fi
  cp -a "$f" "$out"
  COPIED+=("$base")
done

{
  echo "---"
  echo "title: $(yaml_quote "$TITLE")"
  echo "lane: $(yaml_quote "$LANE")"
  echo "date: $DATE"
  echo "time: $(yaml_quote "$TIME")"
  echo "ref: $(yaml_quote "$REF")"
  echo "status: $STATUS"
  echo "ask: $(yaml_quote "$ASK_ONE")"
  echo "---"
} > "$DEST/item.md"
if [[ -n "$BODY_FILE" ]]; then
  [[ -f "$BODY_FILE" ]] || die "body file not found: $BODY_FILE"
  { echo; cat "$BODY_FILE"; echo; } >> "$DEST/item.md"
fi

bash "$ROOT/tools/generate.sh"

git add -- "artifacts/$DATE/$DIRNAME" index.html items.json
# Regenerator rewrites every item index; stage those too.
while IFS= read -r -d '' p; do
  git add -- "$p"
done < <(find artifacts -name index.html -print0 2>/dev/null || true)

if git diff --cached --quiet; then
  die "nothing to commit (unexpected)"
fi

MSG="review(${LANE}): ${TITLE}"
# Keep subject reasonable
if (( ${#MSG} > 72 )); then
  MSG="$(printf '%s' "$MSG" | cut -c1-69)..."
fi
git commit -m "$MSG"

# Rebase again in case something landed during generate, then push with a short retry.
attempts=0
until git pull --rebase origin main && git push origin HEAD:main; do
  attempts=$((attempts + 1))
  (( attempts < 3 )) || die "push failed after ${attempts} attempts"
  sleep 2
done

REL="artifacts/${DATE}/${DIRNAME}/"
echo "posted: https://struktured-labs.github.io/cowir-review/${REL}"
echo "source: https://github.com/struktured-labs/cowir-review/tree/main/${REL}"
