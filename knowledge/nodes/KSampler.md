# Node Spec: KSampler

## Allowed Samplers
- `euler`
- `euler_ancestral`
- `heun`
- `heunpp2`
- `dpm_2`
- `dpm_2_ancestral`
- `lms`
- `dpm_fast`
- `dpm_adaptive`
- `dpmpp_2s_ancestral`
- `dpmpp_sde`
- `dpmpp_sde_gpu`
- `dpmpp_2m`
- `dpmpp_2m_sde`
- `dpmpp_2m_sde_gpu`
- `dpmpp_3m_sde`
- `dpmpp_3m_sde_gpu`
- `ddpm`
- `uni_pc`
- `uni_pc_bh2`

## Allowed Schedulers
- `normal`
- `karras`
- `exponential`
- `sgm_uniform`
- `simple`
- `ddim_uniform`

## Parameter Constraints

| Parameter | Type  | Standard Models | Turbo / Lightning |
|-----------|-------|-----------------|-------------------|
| `steps`   | INT   | 20–35           | 4–8               |
| `cfg`     | FLOAT | 5.0–8.0         | 1.0–2.0           |
| `denoise` | FLOAT | 1.0 (txt2img default); 0.0–1.0 range | same |
