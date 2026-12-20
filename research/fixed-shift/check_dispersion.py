#!/usr/bin/env python3
"""Finite checks for dispersion.tex. Run with python3 -B and NumPy.

The periodic example uses normalized counting measure on a finite circle.
Floating-point checks of identities do not certify limiting estimates.
"""
from fractions import Fraction
from math import gcd, isqrt, pi

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def close(a, b, tol=2e-10):
    err = np.max(np.abs(np.asarray(a) - b))
    assert err < tol, err


def rational_peaks():
    # At X = 2^16 the roughness cutoff is 4. Use an illustrative q=6,
    # which is squarefree and has all its prime factors below 4.
    X = 2**16
    prime = np.ones(2*X + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, isqrt(2*X) + 1):
        if prime[p]:
            prime[p*p::p] = False
    n = np.arange(X, 2*X + 1)
    n = n[(~prime[n]) & (np.gcd(n, 6) == 1)]
    q = 6
    units = [a for a in range(q) if gcd(a, q) == 1]
    for a in units:
        assert min(abs(Fraction(a, q) - Fraction(m, d))
                   for d in range(1, 5) for m in range(d+1)) > Fraction(5, X)
    for u in (-.02, -.01, 0., .01, .02):
        phase = np.exp(2j*pi*u*n/X)
        values = np.array([(phase*np.exp(2j*pi*((a*n) % q)/q)).sum()
                           for a in units])
        close(values.sum()/len(n), phase.mean())  # mu(6) = 1
        assert np.vdot(values, values).real >= abs(phase.sum())**2/len(units)
        close(sum(np.exp(4j*pi*a/q) for a in units), -1)
    print(f"Numerator sum and Cauchy bound at q=6, X={X}, {len(n)} composites, 5 offsets")


def exponent_checks():
    # Exact inequalities, including the worst ends of the exponent ranges.
    F = Fraction
    assert 1 + F(1, 10) - 3*F(29, 100) == F(23, 100) < F(29, 100)
    assert F(30, 100)/3 < F(1, 8)
    # (3+2*kappa)*(1/3-eta) <= 1-(3-2/3)*eta-2*eta^2
    assert 3 - F(2, 3) > 0
    print("Denominator exponents and separation inequalities checked")


def dilation():
    # Compare the positive kernel on pairs with the triangular Fourier sum.
    x = np.arange(41)/41
    w = (np.arange(41)**2+5) % 13
    w = w/w.sum()
    for H in (4, 18, 57):
        j = np.arange(1-H, H)
        for d in (1, 2, 3, 8, 41):
            u = np.exp(2j*pi*d*j[:, None]*x) @ w
            pair = d*(x[:, None]-x)
            kernel = abs(sum(np.exp(2j*pi*k*pair) for k in range(H)))**2/H
            full = np.dot(1-abs(j)/H, abs(u)**2)
            close(full, w @ kernel @ w)
            excluded = (j == 0) | (abs(j*d) == 2)
            assert np.dot(1-abs(j[excluded])/H, abs(u[excluded])**2) <= 3+1e-10
    print("Dilated Fejer identity and excluded terms at 15 length/dilation pairs")


def dual():
    for h in (4, 8, 17, 51, 129, 512, 4096):
        x = np.arange(4*h)/(4*h)
        theta = pi/(h+1)
        v = np.sqrt(2/(h+1))*np.sin(theta*np.arange(1, h+1))
        r = .6/h
        gamma = np.cos(theta) - np.cos(2*pi*r)
        assert gamma > 0
        square = abs(np.fft.fft(v, len(x)))**2
        R = np.fft.ifft(square)[:h+1]
        F = (np.cos(2*pi*x)-np.cos(2*pi*r))*square
        close(R[0], 1.)
        close(np.fft.ifft(F)[:h+1], gamma*R + .5*v[0]*np.r_[0., v])
        assert F[(x >= r) & (x <= 1-r)].max() <= 1e-12
    print("Dual sine polynomial and both boundary terms at 7 degrees through 4096")


def completion():
    # epsilon = 2/5. Model holes at q <= 2 and two extra peaks at q=3.
    # Complete the family under quarter turns. Use integer grid endpoints.
    H0 = 4096
    N, m, h = 4*H0//5, H0//20, 3*H0//5
    period = 48
    size = N*period
    assert N-m > h+2 and size % 12 == 0
    idx = np.arange(size)
    x = idx/size
    centers = np.arange(12)*(size//12)
    holes = np.zeros(size, bool)
    peaks = np.zeros(size, bool)
    terms = []
    for j, center in enumerate(centers):
        radius = size//(2*H0) if j % 3 == 0 else 6
        slots = np.arange(-radius, radius+1)
        pos = (center + slots) % size
        holes[pos] = True
        if j in (4, 8):
            peaks[pos] = True
        y = ((idx-center+size//2) % size - size//2)/size
        kernel = (np.sinc(m*y)/np.sinc(y))**2
        terms.append((kernel, pos, slots % period, (idx-center) % period))
    assert (np.roll(holes, size//4) == holes).all()

    def correct(f):
        # Iterative residual correction is the Neumann series of page 4.
        out = f.copy()
        for step in range(16):
            g = out.copy()
            for kernel, pos, slots, phases in terms:
                values = -g[pos]/kernel[pos]
                wave = np.full(period, -values.sum()/(period-len(pos)))
                wave[slots] = values
                close(wave.mean(), 0.)
                out += kernel*wave[phases]
            if np.max(abs(out[holes])) < 2e-14:
                break
        close(out[holes], 0.)
        close(np.fft.ifft(out-f)[:h+3], 0.)
        return out

    W = correct(np.ones(size))
    assert W[~holes].min() > 1e-5
    close(W, np.roll(W, size//4))
    close(np.mean(W), 1.)
    print(f"Grid size {size}, 12 holes, low modes through {h+2}, "
          f"minimum outside holes {W[~holes].min():.7f}")
    W[holes] = 0.
    B = .0005*peaks/peaks.mean()
    M = .08
    a = 1.01*M
    wave = np.cos(4*pi*x)
    wp = B + (1-B.mean()+2*a*wave)*W
    wm = B + (1-B.mean()-2*a*wave)*W
    assert min(wp.min(), wm.min()) >= 0.
    close(wp[peaks], B[peaks])
    close(wp, np.where(holes, wm, np.roll(wm, size//4)))
    close(np.sort(wp), np.sort(wm))
    for k in (2, 3, 4, 6, 8, 12):
        close(np.mean(wp**k)/np.mean(wm**k), 1.)
    up, um, ub = map(np.fft.ifft, (wp, wm, B))
    for sign, u in ((1, up), (-1, um)):
        target = ub[:h+1].copy()
        target[0] = 1.
        target[2] += sign*a
        close(u[:h+1], target)
        assert sign*u[2].real > M
    diff = up-um
    diff[[2, -2]] = 0.
    close(np.sum(abs(diff)**2), np.mean((wp-wm-4*a*wave)**2))
    assert np.sum(abs(diff)**2) <= 16*a*a*np.mean((W-1)**2)
    print(f"Matched all other modes through {h}, sorted densities and moments through k=12")
    print(f"Illustrative u_2/M = {um[2].real/M:.7f}, {up[2].real/M:.7f}")
    # Check the right inverse on a nonconstant input and the full-circle
    # low modes after smoothing. This is not a numerical spectral factorization.
    profile = 1 + .2*np.cos(2*pi*7*x) - .1*np.cos(2*pi*h*x)
    y = ((idx+size//2) % size-size//2)/size
    J = (np.sinc(8000*y)/np.sinc(y))**8
    J /= J.sum()
    b = np.fft.fft(J)
    assert np.min(b[:h+1].real) > .8
    sharp = (1 + .2*np.cos(2*pi*7*x)/b[7].real
             - .1*np.cos(2*pi*h*x)/b[h].real)
    smoothed = np.fft.ifft(b*np.fft.fft(correct(sharp))).real
    close(np.fft.ifft(smoothed-profile)[:h+1], 0.)
    print("Smoothed right inverse on a nonconstant polynomial checked")


if __name__ == "__main__":
    rational_peaks()
    exponent_checks()
    dilation()
    dual()
    completion()
    print("Finite identities only. No test of an asymptotic twin-prime estimate.")
