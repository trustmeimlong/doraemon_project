from pathlib import Path

import numpy as np
from PIL import Image

KICH_THUOC_DIEM_ANH = (32, 32)
KICH_THUOC_MAU_SAC = (64, 64)
SO_MUC_MAU = 4
DUOI_ANH_HOP_LE = {".jpg", ".jpeg", ".png"}


def doc_anh(nguon):
    return Image.open(nguon).convert("RGB")


def dac_trung_diem_anh(anh):
    anh_nho = anh.resize(KICH_THUOC_DIEM_ANH)
    mang = np.asarray(anh_nho, dtype=np.float32) / 255
    return mang.ravel()


def dac_trung_mau_sac(anh):
    anh_nho = anh.resize(KICH_THUOC_MAU_SAC)
    mang = np.asarray(anh_nho)
    muc = mang // (256 // SO_MUC_MAU)
    so_o_mau = (muc[:, :, 0] * SO_MUC_MAU * SO_MUC_MAU
                + muc[:, :, 1] * SO_MUC_MAU
                + muc[:, :, 2])
    dem = np.bincount(so_o_mau.ravel(), minlength=SO_MUC_MAU ** 3)
    return dem / dem.sum()


CAC_LOAI_DAC_TRUNG = {
    "diem_anh": dac_trung_diem_anh,
    "mau_sac": dac_trung_mau_sac,
}


def liet_ke_anh(thu_muc_du_lieu):
    duong_dan, nhan = [], []
    for thu_muc_con in sorted(Path(thu_muc_du_lieu).iterdir()):
        if not thu_muc_con.is_dir():
            continue
        for tep in sorted(thu_muc_con.iterdir()):
            if tep.suffix.lower() in DUOI_ANH_HOP_LE:
                duong_dan.append(tep)
                nhan.append(thu_muc_con.name)
    return duong_dan, nhan
