#!/usr/bin/env python3
"""Conservative, non-generative JPEG development; one input, one output."""
import argparse
import io
from pathlib import Path
import numpy as np
from PIL import Image, ImageCms, ImageOps, ImageFilter


def bounded(lo, hi):
    def parse(s):
        v = float(s)
        if not np.isfinite(v) or not lo <= v <= hi:
            raise argparse.ArgumentTypeError(f'Expected {lo} to {hi}')
        return v
    return parse


def project(im, quad):
    q = np.asarray(quad, dtype=float).reshape(4, 2)
    edges = np.roll(q, -1, axis=0) - q
    cross = edges[:, 0] * np.roll(edges[:, 1], -1) - edges[:, 1] * np.roll(edges[:, 0], -1)
    if np.any(cross <= 1e-5):
        raise ValueError('Quad must be convex in TL TR BR BL order')
    w, h = im.size
    # Keep aspect ratio; shrink output to avoid upsampling the shorter sampled edges.
    d = q * np.array([w, h])
    lengths = np.linalg.norm(np.roll(d, -1, axis=0) - d, axis=1)
    scale = min(1., lengths[0]/w, lengths[2]/w, lengths[1]/h, lengths[3]/h)
    ow, oh = max(1, int(w*scale)), max(1, int(h*scale))
    if min(ow, oh) < 16:
        raise ValueError('Perspective crop too small')
    dst = [(0, 0), (ow-1, 0), (ow-1, oh-1), (0, oh-1)]
    src = q * np.array([w-1, h-1])
    a, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        a.extend([[x,y,1,0,0,0,-u*x,-u*y], [0,0,0,x,y,1,-v*x,-v*y]])
        b.extend([u,v])
    coeff = np.linalg.solve(np.array(a), np.array(b))
    return im.transform((ow,oh), Image.Transform.PERSPECTIVE, tuple(coeff), Image.Resampling.BICUBIC)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path); p.add_argument('output', type=Path)
    p.add_argument('--exposure', type=bounded(-1,1), default=0., help='Exposure EV, in linear light')
    p.add_argument('--shadows', type=bounded(-.3,.3), default=0., help='Positive lifts shadows')
    p.add_argument('--highlights', type=bounded(-.3,.3), default=0., help='Positive compresses highlights')
    p.add_argument('--contrast', type=bounded(-.3,.3), default=0.)
    p.add_argument('--saturation', type=bounded(.5,1.5), default=1.)
    p.add_argument('--red', type=bounded(.8,1.2), default=1.)
    p.add_argument('--green', type=bounded(.8,1.2), default=1.)
    p.add_argument('--blue', type=bounded(.8,1.2), default=1.)
    p.add_argument('--sharpen', type=bounded(0,1), default=0.)
    p.add_argument('--quad', nargs=8, type=bounded(0,1), help='Normalized source TL TR BR BL coordinates')
    p.add_argument('--quality', type=int, choices=range(90,101), default=96)
    a = p.parse_args()
    if a.output.suffix.lower() not in ('.jpg','.jpeg') or a.output.exists() or a.output.resolve() == a.input.resolve():
        p.error('Output must be a new JPEG file')
    srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB'))
    with Image.open(a.input) as source:
        if getattr(source, 'n_frames', 1) != 1:
            p.error('Only single-frame photos are supported')
        if source.mode not in ('RGB', 'L', 'CMYK'):
            p.error('Unsupported source mode; use a suitable photo developer')
        im = ImageOps.exif_transpose(source)
        icc = im.info.get('icc_profile')
        if icc:
            im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), srgb, outputMode='RGB')
        elif im.mode == 'CMYK':
            p.error('Unprofiled CMYK is unsupported')
        else:
            im = im.convert('RGB')
        if a.quad:
            im = project(im, a.quad)
        if any([a.exposure,a.shadows,a.highlights,a.contrast,a.saturation-1,a.red-1,a.green-1,a.blue-1]):
            x = np.asarray(im, dtype=np.float32) / 255
            if a.exposure or (a.red,a.green,a.blue) != (1,1,1):
                linear = np.where(x <= .04045, x/12.92, ((x+.055)/1.055)**2.4)
                linear *= np.array([a.red,a.green,a.blue],dtype=np.float32) * 2**a.exposure
                # Soft shoulder for positive exposure/gains, avoiding abrupt clipping.
                linear = np.maximum(linear,0)
                linear = np.where(linear > .75, .75+.25*(1-np.exp(-(linear-.75)/.25)),linear) if a.exposure > 0 or max(a.red,a.green,a.blue)>1 else linear
                x = np.where(linear <= .0031308, 12.92*linear, 1.055*linear**(1/2.4)-.055)
            y = x @ np.array([.2126,.7152,.0722], dtype=np.float32)
            z = y + a.shadows*4*y*(1-y)**3 - a.highlights*4*y**3*(1-y) + a.contrast*4*y*(1-y)*(y-.5)
            x += (z-y)[...,None]
            x = z[...,None] + (x-z[...,None])*a.saturation
            im = Image.fromarray(np.rint(np.clip(x,0,1)*255).astype(np.uint8))
        if a.sharpen:
            im = im.filter(ImageFilter.UnsharpMask(radius=1.0, percent=round(100*a.sharpen), threshold=3))
        a.output.parent.mkdir(parents=True,exist_ok=True)
        with a.output.open('xb') as out:
            im.save(out, format='JPEG', quality=a.quality, subsampling=0, icc_profile=srgb.tobytes())
    with Image.open(a.output) as check:
        check.load()
        print(f'{a.input.name} -> {a.output}: {check.width}x{check.height}')

if __name__ == '__main__':
    main()
