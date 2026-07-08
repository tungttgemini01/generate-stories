# Generate Stories

CLI tao tieu thuyet Trung Quoc dai tap bang AI provider. Ban dau co `mock` provider de test offline, va adapters cho Gemini/xAI/OpenAI-compatible.

## Cai Dat Dev

```bash
python3 -m pip install -e .
```

Neu khong muon install package, co the chay:

```bash
python3 -m storygen generate --help
```

## Chay Thu Offline

```bash
python3 -m storygen generate \
  --title "Dai Dao Truong Sinh" \
  --genre tien-hiep \
  --premise "Mot thieu nien tu son thon nhat duoc ngoc bai co." \
  --chapters 5 \
  --chapter-range 3-7 \
  --provider mock \
  --model mock \
  --output output \
  --overwrite
```

Hoac dung config:

```bash
python3 -m storygen generate --config configs/example.json --provider mock --model mock --chapters 5 --overwrite
```

Tool tao 2 file publish chinh:

- `output/Dai Dao Truong Sinh.arc-images.md`
- `output/Dai Dao Truong Sinh.chapters.md`

Va state de resume:

- `output/state.json`
- `output/memory.json`
- `output/outlines.json`
- `output/chapters/0001.md`

## Dung Gemini

```bash
export GEMINI_API_KEY="..."
python3 -m storygen generate \
  --title "Dai Dao Truong Sinh" \
  --genre tien-hiep \
  --premise "Mot thieu nien tu son thon nhat duoc ngoc bai co." \
  --chapters 1000 \
  --chapter-range 900-1100 \
  --provider gemini \
  --model gemini-2.5-pro \
  --output output
```

## Dung xAI Responses API

```bash
export XAI_API_KEY="..."
python3 -m storygen generate \
  --title "Dai Dao Truong Sinh" \
  --genre tien-hiep \
  --premise "Mot thieu nien tu son thon nhat duoc ngoc bai co." \
  --chapters 1000 \
  --provider xai \
  --model grok-4 \
  --output output
```

## Dung OpenCode / OpenAI-Compatible

```bash
export OPENCODE_API_KEY="..."
python3 -m storygen generate \
  --title "Dai Dao Truong Sinh" \
  --genre tien-hiep \
  --premise "Mot thieu nien tu son thon nhat duoc ngoc bai co." \
  --provider opencode \
  --model your-model \
  --endpoint "https://your-endpoint/v1/responses" \
  --output output
```

## Skills

Da cai them tu skills.sh:

- `writing-shape`
- `writing-fragments`
- `writing-beats`

Trong repo co skill noi bo:

- `skills/chinese-novel-writer/SKILL.md`
