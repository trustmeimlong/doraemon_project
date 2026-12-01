from pathlib import Path

from xu_ly_anh import CAC_LOAI_DAC_TRUNG, doc_anh, liet_ke_anh

THU_MUC_DU_LIEU = Path(__file__).parent / "du_lieu"

duong_dan, nhan = liet_ke_anh(THU_MUC_DU_LIEU)
print(len(duong_dan), sorted(set(nhan)))

anh = doc_anh(duong_dan[0])
print(duong_dan[0].name, anh.mode, anh.size)

for ten, ham in CAC_LOAI_DAC_TRUNG.items():
    x = ham(anh)
    print(ten, x.shape, round(x.min(), 3), round(x.max(), 3))
print(round(CAC_LOAI_DAC_TRUNG["mau_sac"](anh).sum(), 3))

loi = 0
for tep in duong_dan:
    try:
        a = doc_anh(tep)
        if CAC_LOAI_DAC_TRUNG["diem_anh"](a).shape != (3072,) or CAC_LOAI_DAC_TRUNG["mau_sac"](a).shape != (64,):
            loi += 1
    except Exception:
        loi += 1
print("Ảnh lỗi:", loi)
