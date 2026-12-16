# Travertino sem emenda, feito por ruído periódico (FFT). Gera pedra.webp e placa.webp na pasta atual
import numpy as np
from PIL import Image, ImageFilter
N = 768
rg = np.random.default_rng(26)
fy = np.fft.fftfreq(N)[:, None] * N
fx = np.fft.fftfreq(N)[None] * N


def ru(sx, sy):
    f = np.exp(-((fx / sx) ** 2 + (fy / sy) ** 2))
    x = np.real(np.fft.ifft2(np.fft.fft2(rg.standard_normal((N, N))) * f))
    return (x - x.mean()) / x.std()


def faz(base, amp, poros, saida):
    L = ru(4, 11) * .8 + ru(7, 60) * .5 + ru(40, 190) * .45 + ru(330, 330) * .55
    P = ru(70, 190) + .6 * ru(170, 300) + .5 * ru(9, 14)
    k = np.quantile(P, 1 - poros)
    M = np.clip((P - k) / .22, 0, 1)
    M = Image.fromarray((np.tile(M, (3, 3)) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.45))
    M = np.asarray(M, float)[N:2 * N, N:2 * N] / 255
    luz = np.roll(M, (2, 1), (0, 1)) - M
    im = np.array(base, float)[None, None] + L[..., None] * np.array(amp)[None, None]
    im = im - M[..., None] * np.array([46, 51, 54]) + np.clip(luz, 0, 1)[..., None] * 22
    Image.fromarray(np.clip(im, 0, 255).astype('uint8')).save(saida, quality=84, method=6)


faz((229, 221, 210), (3.2, 3.6, 4.2), .005, 'pedra.webp')
faz((217, 206, 192), (4, 4.4, 5), .006, 'placa.webp')
