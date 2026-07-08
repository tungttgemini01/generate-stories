# Prompt / Plan: Tool Tao Truyen Tieu Thuyet Trung Quoc Dai Tap

## Muc tieu

Xay dung mot CLI tool de generate truyen tieu thuyet Trung Quoc dai tap, mac dinh khoang 1000 chuong. Nguoi dung co the input so chuong muc tieu hoac input khoang chuong, vi du `900-1100`, tool co the viet it hon hoac nhieu hon trong khoang do neu cau truc truyen can thiet.

Tool phai cho phep input the loai truyen. Dua vao the loai duoc input, tool tao story bible, outline tong the, arc, outline tung chuong va noi dung chuong.

## The loai can ho tro

- Tien hiep
- Huyen huyen
- Kiem hiep
- Do thi
- Ngon tinh
- Cung dau
- He thong
- Xuyen khong
- Trong sinh
- Mat the
- Linh di / kinh di phuong Dong

Tool nen thiet ke mo rong de them the loai moi bang config/prompt template.

## API Provider

Tool can co provider abstraction de ho tro nhieu API:

- Google AI Studio / Gemini: `https://aistudio.google.com/app/api-keys`
- xAI Responses API: `https://api.x.ai/v1/responses`
- OpenCode hoac API OpenAI-compatible neu endpoint/model duoc cau hinh

Khong hardcode API key. Su dung bien moi truong:

- `GEMINI_API_KEY`
- `XAI_API_KEY`
- `OPENCODE_API_KEY`
- `OPENAI_API_KEY` neu endpoint OpenAI-compatible can dung format nay

CLI nen cho phep:

```bash
storygen generate \
  --title "Ten Truyen" \
  --genre tien-hiep \
  --chapters 1000 \
  --chapter-range 900-1100 \
  --provider gemini \
  --model gemini-2.5-pro \
  --premise "Mot thieu nien tu son thon..." \
  --output output/
```

## Output Bat Buoc: 2 File Theo Ten Truyen

Vi khong the co 2 file cung mot ten trong cung mot thu muc, dung ten truyen da sanitize lam base name va them hau to ro nghia.

Vi du title: `Dai Dao Truong Sinh`

Tool tao:

1. `Dai Dao Truong Sinh.arc-images.md`
   - Chua ten truyen.
   - Chua mo ta truyen.
   - Chua danh sach arc.
   - Moi arc co:
     - ten arc
     - mo ta arc
     - khoang chuong du kien
     - nhan vat/chuyen bien chinh
     - prompt tao anh cho arc do

2. `Dai Dao Truong Sinh.chapters.md`
   - Chi chua ten chuong va noi dung truyen.
   - Format de doc va de export:

```markdown
# Dai Dao Truong Sinh

## Chuong 1: Ten Chuong

Noi dung chuong...

## Chuong 2: Ten Chuong

Noi dung chuong...
```

Ngoai 2 file bat buoc, tool co the luu state phu de resume:

- `state.json`
- `memory.json`
- `outlines.json`
- `chapters/0001.md`

Nhung file publish/export cuoi cung phai gom it nhat 2 file markdown o tren.

## Pipeline Generate

1. Tao story bible:
   - premise
   - tone
   - the gioi
   - he thong suc manh
   - canh gioi
   - phe phai
   - bao vat/cong phap
   - nhan vat chinh/phu/phan dien
   - cac bi mat dai han

2. Tao dai cuong toan truyen:
   - chia thanh volume/arc
   - vi du 1000 chuong = 20 arc x 50 chuong
   - moi arc co muc tieu, xung dot, cao trao, ket qua

3. Tao file arc/image prompt:
   - sinh mo ta truyen tong quat
   - sinh prompt tao anh rieng cho tung arc
   - prompt anh nen ro boi canh, nhan vat chinh, tone, trang phuc, anh sang, khong gian, visual motif

4. Tao outline tung chuong:
   - ten chuong
   - muc tieu chuong
   - su kien chinh
   - nhan vat xuat hien
   - thong tin continuity can nho

5. Generate noi dung tung chuong:
   - viet theo outline chuong
   - giu nhat quan voi memory
   - cuoi chuong nen co hook/cliffhanger tuy the loai

6. Cap nhat memory sau moi chuong:
   - nhan vat moi
   - quan he
   - canh gioi
   - vat pham
   - loi hua/cau hoi chua giai
   - su kien khong duoc mau thuan

7. Resume:
   - neu job dung o chuong 437, chay lai tiep tu chuong 438
   - khong generate lai cac chuong da xong tru khi co flag `--overwrite`

## Skill Plan

Da list curated skills tu `openai/skills`. Ket qua hien tai khong co skill chuyen ve creative writing hoac tieu thuyet Trung Quoc de install truc tiep.

Da kiem tra them `skills.sh`. Trang nay gioi thieu skills la kha nang tai su dung cho AI agents va hien thi cach cai bang `npx skills add <owner/repo>`. Cac skill viet lach tim thay co lien quan:

- `writing-shape` tu `mattpocock/skills`: shape raw material thanh bai viet.
- `writing-fragments` tu `mattpocock/skills`: thu thap fragments lam nguyen lieu viet.
- `writing-beats` tu `mattpocock/skills`: viet theo beat/journey.

Da install 3 skill tren vao Codex tu GitHub path:

- `skills/in-progress/writing-shape`
- `skills/in-progress/writing-fragments`
- `skills/in-progress/writing-beats`

Luu y: cac skill nay ho tro workflow viet/structure, khong phai skill chuyen ve tieu thuyet Trung Quoc. Tool van can skill/prompt noi bo `chinese-novel-writer`.

Huong xu ly:

1. Neu sau nay co GitHub skill phu hop, install bang `skill-installer`.
2. Trong phase dau, tao skill noi bo cho project, vi du `chinese-novel-writer`, gom:
   - quy tac the loai tien hiep/huyen huyen/kiem hiep/do thi/ngon tinh
   - cau truc 1000 chuong
   - template story bible
   - template arc
   - template chapter outline
   - template chapter prose
   - quy tac continuity
   - quy tac tao prompt anh cho arc

Danh sach curated skills da kiem tra:

- aspnet-core
- chatgpt-apps
- cli-creator
- cloudflare-deploy
- define-goal
- figma
- figma-code-connect-components
- figma-create-design-system-rules
- figma-create-new-file
- figma-generate-design
- figma-generate-library
- figma-implement-design
- figma-use
- gh-address-comments
- gh-fix-ci
- hatch-pet
- jupyter-notebook
- linear
- migrate-to-codex
- netlify-deploy
- notion-knowledge-capture
- notion-meeting-intelligence
- notion-research-documentation
- notion-spec-to-implementation
- openai-docs
- pdf
- playwright
- playwright-interactive
- render-deploy
- screenshot
- security-best-practices
- security-ownership-map
- security-threat-model
- sentry
- speech
- transcribe
- vercel-deploy
- winui-app
- yeet

Khong install skill nao trong danh sach tren vi khong phu hop truc tiep voi yeu cau viet truyen dai tap.

## Roadmap De Xuat

### Phase 1: CLI toi thieu

- Scaffold Python package.
- Them CLI `storygen`.
- Doc config YAML/JSON.
- Tao provider interface.
- Implement Gemini provider truoc.
- Generate story bible, arc list, image prompts va 3-5 chuong thu nghiem.
- Tao du 2 file output bat buoc:
  - `<Ten Truyen>.arc-images.md`
  - `<Ten Truyen>.chapters.md`

### Phase 2: Generate dai tap co resume

- Them `state.json`, `memory.json`, `outlines.json`.
- Them retry/backoff/rate limit.
- Generate theo batch arc/chuong.
- Resume khi bi dung giua chung.
- Them xAI provider.

### Phase 3: Chat luong va continuity

- Them continuity checker.
- Them chapter length checker.
- Them revise pass neu chuong qua ngan, lap y, sai nhan vat hoac mau thuan canh gioi.
- Them genre-specific prompt templates.
- Them skill noi bo `chinese-novel-writer`.

### Phase 4: Export va van hanh

- Export markdown full.
- Export TXT/EPUB neu can.
- Them command `validate`.
- Them command `resume`.
- Them command `compile`.
- Them test unit cho config, provider mock, resume logic va exporter.

## Tieu Chi Hoan Thanh

- Chay duoc CLI tu repo.
- Nhap title/genre/chapter count/provider/model/premise.
- Tao du 2 file output theo base name la ten truyen.
- Co the generate thu 3-5 chuong bang mock provider hoac real provider.
- Co state de resume.
- Khong hardcode API key.
- Co README huong dan setup va chay.
