"""Reproduces every derived value in Section 3 of the paper.
Run:  python3 calculations.py
Inputs below come from Sections 2.1 and 2.4 of the paper. The four active-power
values are the paper's estimates (datasheet-class IDD currents): replace them
with your own datasheet-derived numbers if you refine them."""

def bw(rate_mts, width_bits, channels):          # GB/s
    return rate_mts * width_bits * channels / 8000
def tcas(cl, rate_mts):                          # ns
    return cl * 2000 / rate_mts
def ebit(p_mw, gbps):                            # pJ/bit  (mW / Gbps)
    return p_mw / gbps

# ---- DRAM ----
ddr5   = bw(4800, 64, 2);  lp5 = bw(6400, 16, 4)
ddr5_s = ddr5 * 0.80;      lp5_s = lp5 * 0.80          # 80 % utilisation assumption
e_ddr5 = ebit(4630, ddr5_s * 8); e_lp5 = ebit(1140, lp5_s * 8)
print(f"DDR5-4800 peak {ddr5:.2f} GB/s, sustained {ddr5_s:.2f} GB/s, {e_ddr5:.2f} pJ/bit, tCAS {tcas(40,4800):.2f} ns")
print(f"LPDDR5-6400 peak {lp5:.2f} GB/s, sustained {lp5_s:.2f} GB/s, {e_lp5:.2f} pJ/bit")
print(f"Energy reduction {100*(1-e_lp5/e_ddr5):.1f} %, bandwidth ratio {100*lp5/ddr5:.1f} %, "
      f"per-pin rate +{100*(6400/4800-1):.1f} %")
# ---- Storage ----
nvme_link = 16e9 * 4 * 128/130 / 8 / 1e9                 # GB/s
ufs_link  = 23.2 * 2 / 8                                 # GB/s (raw line rate)
e_nvme = ebit(3000, 7.20 * 8); e_ufs = ebit(640, 4.40 * 8)
print(f"NVMe link {nvme_link:.2f} GB/s, {e_nvme:.2f} pJ/bit | UFS link {ufs_link:.2f} GB/s, {e_ufs:.2f} pJ/bit")
print(f"DRAM/storage sequential ratio: PC {ddr5_s/7.20:.1f}x, mobile {lp5_s/4.40:.1f}x")
# ---- Sensitivity ----
print(f"DDR5-6400 CL52: peak {bw(6400,64,2):.2f} GB/s (+{100*(bw(6400,64,2)/ddr5-1):.1f} %), "
      f"tCAS {tcas(52,6400):.2f} ns ({100*(1-tcas(52,6400)/tcas(40,4800)):.1f} % lower)")
print(f"LPDDR5X-8533 peak {bw(8533.33,16,4):.2f} GB/s vs 128-bit DDR5-4400 {bw(4400,64,2):.2f} GB/s")
