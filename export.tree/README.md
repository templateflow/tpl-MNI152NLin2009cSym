# ICBM 152 Nonlinear Symmetric template, version 2009c

An unbiased, left-right symmetric average of the T1-weighted, T2-weighted and PD-weighted MRI scans
of 152 young adults from the International Consortium for Brain Mapping (ICBM), built at the
Montreal Neurological Institute (MNI) by Fonov et al. (2009, 2011).
It is one of six ICBM 2009 nonlinear templates that the MNI distributes
(https://nist.mni.mcgill.ca/icbm-152-nonlinear-atlases-2009/).
All six describe the same anatomy and differ in sampling and preprocessing:
the 2009c versions were corrected for intensity non-uniformity with N3 version 1.11,
and their sampling differs from the 2009a versions.

## Participants

152 healthy young adults (86 men, 66 women), aged 18 to 44 years (mean 25.0, SD 4.9),
scanned on a Philips 1.5 T Gyroscan at the MNI as part of the ICBM project
(Mazziotta et al., 1995). These are the subjects of the linear ICBM152 template.

- T1w: spoiled gradient echo, sagittal, 140 contiguous 1 mm slices,
  TR 18 ms, TE 10 ms, flip angle 30°.
- PDw and T2w: dual-contrast fast spin echo, axial, TR 3300 ms, TE 34 ms and 120 ms,
  2 mm slices.

## Methods

Each scan was corrected for intensity non-uniformity (N3; Sled et al., 1998),
its intensities scaled linearly to the range of the ICBM152 template,
registered linearly (nine parameters) to the ICBM152 stereotaxic space with `mritotal`
(Collins et al., 1994), and brain-masked with BET (Smith, 2002).

The T1w average was then built iteratively, starting from the linear ICBM152 template:
at each iteration, every scan was registered nonlinearly to the current average with ANIMAL
(Collins et al., 1995), and a new average was computed from the registered scans,
with registrations at finer scales as the iterations went on (20 iterations until convergence).
For the symmetric template, each scan was registered twice per iteration, as it is and flipped
left to right, with the two mappings constrained to agree, and each new average was replaced by
its mean with its mirror image, so that the average is symmetric (Fonov et al., 2011).

The T2w, PDw and tissue probability maps were averaged with the deformations estimated on the
T1w scans. The tissue probability maps (CSF, GM, WM) come from a genetic tissue classification
of each T1w scan (Tohka et al., 2007), followed by a partial volume estimation that used the three
contrasts (Tohka et al., 2004). The MNI also distributes a brain mask, an eye mask and a face mask
of the template.

## Files

The files come from the MNI's NIfTI distribution (`mni_icbm152_nlin_sym_09c_nifti.zip`).
`scripts/sanitize.py` reoriented them to RAS, set their data types (int16 for the atlas, uint8 for
masks, float32 for probability maps), and labelled their coordinates as MNI152 space (NIfTI sform
and qform codes 4). The T1w, T2w and PD images are stored as int16 with a scaling slope
(`scl_slope` about 0.003, `scl_inter` 0; `scripts/rescale_intensities.py`), so they read as the
MNI's values within 0.0016. The copies added to TemplateFlow in 2020 had only 99 to 105 distinct
intensities, because `scripts/sanitize.py` cast the MNI's values to int16 without their scaling,
which truncated them to whole numbers; they were replaced in December 2026.

| Files | Content |
|---|---|
| `res-1` `T1w`, `T2w`, `PD` | The averages, at 1 mm (193 × 229 × 193 voxels) |
| `res-1` `label-{CSF,GM,WM}_probseg` | Tissue probability maps |
| `res-1` `desc-brain_mask`, `desc-eye_mask` | Brain and eye masks |
| `res-4` `desc-face_mask` | Face mask, on the 4 mm grid the MNI distributes it on |
| `atlas-CerebrA` | The CerebrA atlas (below) |

## CerebrA atlas

The Cerebrum Atlas (CerebrA; Manera et al., 2020) labels 51 cortical and subcortical regions per
hemisphere on this template, from the Mindboggle-101 labels (Klein & Tourville, 2012), registered
to the template and corrected by hand. [docs/atlases/CerebrA.md](docs/atlases/CerebrA.md)
describes how it was made and evaluated.

## License

The template is distributed under the MNI's copyright notice (`LicenseRef-HPND-MNI`, in `LICENSE`).
CerebrA is distributed under CC0 1.0 (`tf::docs/licenses/CC0-1.0.txt`).

## References

- Collins DL, Neelin P, Peters TM, Evans AC (1994). Automatic 3D intersubject registration of MR
  volumetric data in standardized Talairach space. J Comput Assist Tomogr 18(2):192-205.
  https://doi.org/10.1097/00004728-199403000-00005
- Collins DL, Holmes CJ, Peters TM, Evans AC (1995). Automatic 3-D model-based neuroanatomical
  segmentation. Hum Brain Mapp 3(3):190-208. https://doi.org/10.1002/hbm.460030304
- Fonov VS, Evans AC, McKinstry RC, Almli CR, Collins DL (2009). Unbiased nonlinear average
  age-appropriate brain templates from birth to adulthood. NeuroImage 47(S1):S102.
  https://doi.org/10.1016/S1053-8119(09)70884-5
- Fonov V, Evans AC, Botteron K, Almli CR, McKinstry RC, Collins DL (2011). Unbiased average age-appropriate atlases for pediatric studies. NeuroImage
  54(1):313-327. https://doi.org/10.1016/j.neuroimage.2010.07.033
- Klein A, Tourville J (2012). 101 labeled brain images and a consistent human cortical labeling
  protocol. Front Neurosci 6:171. https://doi.org/10.3389/fnins.2012.00171
- Manera AL, Dadar M, Fonov V, Collins DL (2020). CerebrA, registration and manual label correction
  of Mindboggle-101 atlas for MNI-ICBM152 template. Sci Data 7:237.
  https://doi.org/10.1038/s41597-020-0557-9
- Mazziotta JC, Toga AW, Evans A, Fox P, Lancaster J (1995). A probabilistic atlas of the human
  brain: theory and rationale for its development. NeuroImage 2(2):89-101.
  https://doi.org/10.1006/nimg.1995.1012
- Sled JG, Zijdenbos AP, Evans AC (1998). A nonparametric method for automatic correction of
  intensity nonuniformity in MRI data. IEEE Trans Med Imaging 17(1):87-97.
  https://doi.org/10.1109/42.668698
- Smith SM (2002). Fast robust automated brain extraction. Hum Brain Mapp 17(3):143-155.
  https://doi.org/10.1002/hbm.10062
- Tohka J, Zijdenbos A, Evans A (2004). Fast and robust parameter estimation for statistical
  partial volume models in brain MRI. NeuroImage 23(1):84-97.
  https://doi.org/10.1016/j.neuroimage.2004.05.007
- Tohka J, Krestyannikov E, Dinov ID, MacKenzie-Graham A, Shattuck DW, Ruotsalainen U, Toga AW
  (2007). Genetic algorithms for finite mixture model based voxel classification in neuroimaging.
  IEEE Trans Med Imaging 26(5):696-711. https://doi.org/10.1109/TMI.2007.895453
