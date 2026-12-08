import math
import numpy as np
import matplotlib.pyplot as plt

TxPower_BS = 46
TxPower_UE = 24
AntGain_BS = 21
MIMOGain = 3
FeederLoss_BS = 2.9
FeederLoss_UE = 0
PenetrationM = 15
IM = 1
NoiseFigure_BS = 2.4
NoiseFigure_UE = 6
f_MHz = 1800
f_GHz = 1.8
BW_UL = 10e6
BW_DL = 20e6
ReqSINR_UL = 4
ReqSINR_DL = 2
h_BS = 30
h_ms = 1.5
Area_Macro = 100
Area_Micro = 4

N_UL = -174 + 10 * math.log10(BW_UL)
N_DL = -174 + 10 * math.log10(BW_DL)

RxSens_BS = NoiseFigure_BS + N_UL + ReqSINR_UL
RxSens_UE = NoiseFigure_UE + N_DL + ReqSINR_DL

MAPL_UL = TxPower_UE - FeederLoss_UE + AntGain_BS + MIMOGain - IM - PenetrationM - RxSens_BS
MAPL_DL = TxPower_BS - FeederLoss_BS + AntGain_BS + MIMOGain - IM - PenetrationM - RxSens_UE

print("БЮДЖЕТ КАНАЛОВ: ")
print(f"Тепловой шум UL: {N_UL:.2f} дБм")
print(f"Тепловой шум DL: {N_DL:.2f} дБм")
print(f"RxSens BS (UL): {RxSens_BS:.2f} дБм")
print(f"RxSens UE (DL): {RxSens_UE:.2f} дБм")
print(f"MAPL_UL: {MAPL_UL:.2f} дБ")
print(f"MAPL_DL: {MAPL_DL:.2f} дБ\n")

def pl_fsmp(d_km):
    return 20 * math.log10(d_km) + 20 * math.log10(f_MHz) + 32.44

def pl_umi(d_m):
    return 26 * math.log10(f_GHz) + 22.7 + 36.7 * math.log10(d_m)

def pl_cost(d_km):
    A = 46.3 
    B = 33.9
    a = 3.2 * (math.log10(11.75 * h_ms))**2 - 4.97
    if d_km >= 1:
        s = 44.9 - 6.55 * math.log10(f_MHz)
    else:
        s = (47.88 + 13.9 * math.log10(f_MHz) - 13.9 * math.log10(h_BS)) / math.log10(50)
    return A + B * math.log10(f_MHz) - 13.82 * math.log10(h_BS) - a + s * math.log10(d_km)

def find_radius(mapl, func, d_min, d_max, step=0.001):
    d = d_min
    while d <= d_max:
        if func(d) >= mapl:
            return d
        d += step
    return d_max

R_macro_ul = find_radius(MAPL_UL, pl_cost, 0.01, 10)
R_macro_dl = find_radius(MAPL_DL, pl_cost, 0.01, 10)
R_macro = min(R_macro_ul, R_macro_dl)

R_micro_ul_m = find_radius(MAPL_UL, pl_umi, 1, 5000)
R_micro_dl_m = find_radius(MAPL_DL, pl_umi, 1, 5000)
R_micro_ul = R_micro_ul_m / 1000
R_micro_dl = R_micro_dl_m / 1000
R_micro = min(R_micro_ul, R_micro_dl)

print("РАДИУСЫ СОТ: ")
print(f"Макросота: UL = {R_macro_ul:.3f} км, DL = {R_macro_dl:.3f} км")
print(f"Итоговый радиус макросоты: {R_macro:.3f} км")
print(f"Микросота: UL = {R_micro_ul:.3f} км, DL = {R_micro_dl:.3f} км")
print(f"Итоговый радиус микросоты: {R_micro:.3f} км\n")

S_macro = 1.95 * R_macro**2
S_micro = 1.95 * R_micro**2
N_macro = math.ceil(Area_Macro / S_macro)
N_micro = math.ceil(Area_Micro / S_micro)

print("РЕЗУЛЬТАТ: ")
print(f"Площадь соты макросоты: {S_macro:.3f} кв.км")
print(f"БС для 100 кв.км: {N_macro} шт.")
print(f"Площадь соты микросоты: {S_micro:.3f} кв.км")
print(f"БС для 4 кв.км: {N_micro} шт.\n")

d_arr = np.linspace(0.01, 10, 1000)
pl_fsmp_arr = [pl_fsmp(d) for d in d_arr]
pl_cost_arr = [pl_cost(d) for d in d_arr]
pl_umi_arr = [pl_umi(d * 1000) for d in d_arr]

plt.figure(figsize=(10, 6))
plt.plot(d_arr, pl_fsmp_arr, '--', label='FSMP')
plt.plot(d_arr, pl_cost_arr, label='COST 231 (макросота)', linewidth=2)
plt.plot(d_arr, pl_umi_arr, label='UMi NLOS (микросота)', linewidth=2)
plt.axhline(MAPL_UL, color='r', linestyle=':', label=f'MAPL UL = {MAPL_UL:.1f} дБ')
plt.axhline(MAPL_DL, color='g', linestyle=':', label=f'MAPL DL = {MAPL_DL:.1f} дБ')

plt.title('Потери сигнала от расстояния')
plt.xlabel('Расстояние, км')
plt.ylabel('Потери, дБ')
plt.xlim(0, 10)
plt.ylim(80, 160)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()