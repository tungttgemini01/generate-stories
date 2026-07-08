from __future__ import annotations

import re

from .base import Provider


class MockProvider(Provider):
    def generate(
        self,
        prompt: str,
        system: str,
        temperature: float = 0.8,
        max_tokens: int = 4096,
    ) -> str:
        chapter_match = re.search(r"Chuong so: (\d+)", prompt)
        if chapter_match:
            number = int(chapter_match.group(1))
            return (
                f"# Chuong {number}: Gio Noi Noi Len\n\n"
                "Binh minh phu len mai ngoi cu cua tran nho, keo theo tieng chuong tu xa vong lai. "
                "Nhan vat chinh dung truoc cua nha, nam chat manh ngoc bai da nut, biet rang ngay hom nay se khong con la mot ngay binh thuong.\n\n"
                "Mot vi khach la mat xuat hien giua con mua bui, de lai mot cau noi ve mon no nam xua va con duong dan den tong mon. "
                "Sau lung chang, nhung anh mat tham lam da bat dau chuyen dong trong bong toi.\n\n"
                "Khi dem xuong, ngoc bai dot nhien toa sang, hien len bon chu co: 'Thien men da mo'."
            )

        if "story bible" in prompt.lower():
            return (
                "# Story Bible\n\n"
                "Mot thieu nien bi xem thuong tinh co mo ra bi mat ve huyet mach co xua va bi cuon vao vong xoay tong mon, an cuu, thien kiep. "
                "Truyen theo tone tang tien cham, moi thang loi deu co gia phai tra.\n\n"
                "## The gioi\nDai luc chia thanh cuu chau, moi chau co tong mon, the gia va bi canh rieng.\n\n"
                "## Canh gioi\nLuyen Khi, Truc Co, Kim Dan, Nguyen Anh, Hoa Than, Phan Hu, Dai Thua.\n"
            )

        return (
            "Arc 1: Moc Son Phong Van | 1-50 | Thieu nien roi que nha, vao tong mon, phat hien than phan. | "
            "cinematic Chinese xianxia mountain village, young cultivator, jade pendant, dawn mist\n"
            "Arc 2: Noi Mon Tranh Dau | 51-100 | Noi mon thi luyen va am muu the gia bat dau. | "
            "cinematic immortal sect courtyard, sword light, tense disciples, ancient robes"
        )
