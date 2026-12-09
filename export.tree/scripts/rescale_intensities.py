"""Write an average of tpl-MNI152NLin2009cSym (T1w, T2w or PD) from the MNI's file.

The MNI's NIfTI distribution of the template (mni_icbm152_nlin_sym_09c_nifti.zip, June 2010)
stores each average as int16 with its own scl_slope (about 0.0015) and scl_inter (about 49),
so the background is stored as -32768. The copies added to TemplateFlow in 2020 were cast to
int16 without their scaling, which truncated the values to whole numbers (about 100 levels).

This script reads the MNI's values x and stores round(x / slope) as int16, with
scl_slope = max(x) / 32767 and scl_inter 0: the largest value sets the scale, never a negative
outlier (an interpolation artefact). The file reads as the MNI's values within half a step
(0.0016), and a background near 0 is stored near 0. A value below -max(x) would not fit in
int16 (casting would wrap it to a bright value), so the script stops instead. Grid, affine
and header follow the MNI's file, with sform and qform codes 4 (MNI152) and millimetre units,
as scripts/sanitize.py set them.

Usage: python rescale_intensities.py MNI_FILE OUT_FILE
e.g.   python rescale_intensities.py mni_icbm152_t1_tal_nlin_sym_09c.nii \
           tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.as_closest_canonical(nb.load(src))
x = im.get_fdata(dtype=np.float64)
slope = x[x > 0].max() / np.iinfo(np.int16).max
data = np.round(x / slope)
if data.min() < np.iinfo(np.int16).min:
    raise SystemExit(
        f'{src}: its minimum, {x.min():g}, is below {np.iinfo(np.int16).min * slope:g}, '
        'the lowest value int16 holds with this slope'
    )
hdr = im.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), im.affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(im.affine, 4)
nii.header.set_qform(im.affine, 4)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
