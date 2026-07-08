from __future__ import annotations

from .models import Arc, StoryConfig


GENRE_GUIDES: dict[str, str] = {
    "tien-hiep": "Tien hiep: tu chan, canh gioi, dao tam, nhan qua, tong mon, bi canh, phap bao, thien kiep.",
    "huyen-huyen": "Huyen huyen: the gioi tuong tuong rong, huyet mach, than ma, co tich, chien tranh dai luc.",
    "kiem-hiep": "Kiem hiep: giang ho, mon phai, an cuu, hiep nghia, bi kip, quyet dau, tinh than vo dao.",
    "do-thi": "Do thi: xa hoi hien dai, thuong chien, than phan bi mat, nang luc dac biet, quan he loi ich.",
    "ngon-tinh": "Ngon tinh: cam xuc, quan he, xung dot gia dinh/than phan, truong luc tinh cam, ket cau slow burn.",
    "cung-dau": "Cung dau: hau cung, quyen muu, phe phai, nghi le, bi mat huyet thong, nu chinh tinh te.",
    "he-thong": "He thong: nhiem vu, thuong phat, chi so, nang cap, gioi han ro, tranh lam he thong qua tien loi.",
    "xuyen-khong": "Xuyen khong: lech thoi dai, sinh ton, thay doi van menh, khai thac tri thuc hien dai co gioi han.",
    "trong-sinh": "Trong sinh: ky uc doi truoc, sua sai, bao thu, tranh lap lai bi kich, butterfly effect.",
    "mat-the": "Mat the: sinh ton, tai nguyen, can cu, tien hoa, dao duc trong khung hoang, hi vong mong manh.",
    "linh-di": "Linh di phuong Dong: quy tac sieu nhien, nhan qua, cam ky, lang mo, nghiep bao, khong khi am anh.",
}


def genre_guide(genre: str) -> str:
    return GENRE_GUIDES.get(genre, f"The loai tuy bien: {genre}. Giu dung quy uoc va ky vong doc gia cua the loai nay.")


def system_prompt(config: StoryConfig) -> str:
    return "\n".join(
        [
            "Ban la tac gia chuyen viet tieu thuyet mang Trung Quoc dai tap.",
            "Viet bang tieng Viet, uu tien van phong ro, co nhip cau chuong hoi, giau hinh anh nhung khong lan man.",
            "Giu continuity nghiem ngat: ten nhan vat, canh gioi, vat pham, loi hua, phe phai va dong co.",
            "Moi cau tra loi phai dung format duoc yeu cau, khong chen giai thich ngoai le.",
            genre_guide(config.genre),
        ]
    )


def story_bible_prompt(config: StoryConfig) -> str:
    return f"""Tao story bible cho tieu thuyet dai tap.

Ten truyen: {config.title}
The loai: {config.genre}
So chuong muc tieu: {config.chapters}
Khoang chuong cho phep: {config.chapter_range or "khong co"}
Premise: {config.premise}

Can co cac muc:
1. Mo ta truyen 3-5 cau
2. Tone va loi hua voi doc gia
3. The gioi
4. He thong suc manh/canh gioi
5. Nhan vat chinh
6. Nhan vat phu quan trong
7. Phe phai
8. Bi mat dai han
9. Quy tac continuity
"""


def arc_outline_prompt(config: StoryConfig, arc_count: int) -> str:
    return f"""Tao {arc_count} arc cho tieu thuyet.

Ten truyen: {config.title}
The loai: {config.genre}
Premise: {config.premise}
Tong chuong muc tieu: {config.chapters}

Moi arc can co:
- Ten arc
- Khoang chuong
- Mo ta arc 3-5 cau
- Chuyen bien nhan vat
- Xung dot chinh
- Ket qua arc
- Prompt tao anh cho arc bang tieng Anh, cinematic, ro nhan vat/boi canh/trang phuc/tone.
"""


def chapter_prompt(config: StoryConfig, arc: Arc, chapter_index: int, memory: str) -> str:
    return f"""Viet mot chuong tieu thuyet.

Ten truyen: {config.title}
The loai: {config.genre}
Arc hien tai: {arc.title} ({arc.start_chapter}-{arc.end_chapter})
Mo ta arc: {arc.summary}
Chuong so: {chapter_index}
Memory continuity:
{memory or "- Chua co su kien truoc do."}

Yeu cau output:
# Chuong {chapter_index}: <ten chuong>

<noi dung chuong>

Quy tac:
- Chi viet chuong, khong giai thich.
- Giu dung continuity.
- Tao mot su kien tien trien ro.
- Cuoi chuong co hook tu nhien.
"""
