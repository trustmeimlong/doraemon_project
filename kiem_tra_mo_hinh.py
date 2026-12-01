from pathlib import Path

import joblib

from xu_ly_anh import CAC_LOAI_DAC_TRUNG, doc_anh

THU_MUC_DU_LIEU = Path(__file__).parent / "du_lieu"
TEP_MO_HINH = Path(__file__).parent / "mo_hinh" / "knn_doraemon.joblib"

goi_mo_hinh = joblib.load(TEP_MO_HINH)
print(list(goi_mo_hinh.keys()))
print(goi_mo_hinh["loai_dac_trung"])
print(goi_mo_hinh["mo_hinh"])
print(len(goi_mo_hinh["duong_dan_anh_huan_luyen"]), goi_mo_hinh["duong_dan_anh_huan_luyen"][:3])
print(goi_mo_hinh["mo_hinh"].n_samples_fit_)

tao_dac_trung = CAC_LOAI_DAC_TRUNG[goi_mo_hinh["loai_dac_trung"]]
anh_dau_tien = doc_anh(THU_MUC_DU_LIEU / goi_mo_hinh["duong_dan_anh_huan_luyen"][0])
x = tao_dac_trung(anh_dau_tien).reshape(1, -1)
khoang_cach, vi_tri = goi_mo_hinh["mo_hinh"].kneighbors(x, n_neighbors=1)
print(khoang_cach[0][0], vi_tri[0][0])
