# CerebrA: the Cerebrum Atlas

The Cerebrum Atlas (CerebrA; Manera et al., 2020) labels 51 regions per hemisphere (102 labels)
on the ICBM 2009c Nonlinear Symmetric template: the 31 cortical regions of the
Desikan-Killiany-Tourville protocol, 17 non-cortical structures (ventricles, deep gray matter,
cerebellar gray and white matter, brainstem, ventral diencephalon, optic chiasm, basal
forebrain), and three groups of vermal lobules (I-V, VI-VII, VIII-X).

## Methods

CerebrA starts from Mindboggle-101 (Klein & Tourville, 2012): the T1-weighted scans of 101 healthy
participants, whose cortical labels FreeSurfer drew on their surfaces and the authors of
Mindboggle-101 then edited by hand, following the Desikan-Killiany-Tourville protocol, and whose
non-cortical labels were converted from Neuromorphometrics' BrainCOLOR labels.

The authors registered the Mindboggle-101 average template to the symmetric ICBM 2009c template,
first linearly (nine parameters, `bestlinreg_s2` of the MINC tools) and then nonlinearly (ANTs,
with masks of both images), and resampled the Mindboggle-101 labels with the same transforms
(nearest neighbor). After a visual check of the registration, they corrected the labels of the
right hemisphere by hand in Display (MINC Tool Kit) and mirrored them onto the left hemisphere,
which the template's symmetry allows. The largest corrections were:

- the optic chiasm, almost absent and misplaced after registration, redrawn with the optic tracts;
- the boundaries of the inferior lateral ventricles and the fourth ventricle, drawn with an
  intensity threshold between CSF and tissue;
- the cerebellar vermis, split into right and left labels;
- the brainstem, redrawn, with the cerebellar white matter labels removed from it and its rostral
  boundary improved.

## Evaluation

Between each CerebrA label and its Mindboggle-101 label after registration, the Dice kappa was
0.73 ± 0.18 on average; it was below 0.6 for the labels that needed the most correction (optic
chiasm, inferior lateral ventricles, fourth ventricle, vermis). On 10 regions corrected again,
the Dice kappa was 0.88 ± 0.03 for the same rater and 0.83 ± 0.05 for a second rater.

## Files

- `atlas-CerebrA_res-1_dseg.nii.gz`: the labels, on the 1 mm grid of the template.
- `atlas-CerebrA_dseg.tsv`: one row per label and hemisphere, with the values of
  `CerebrA_LabelDetails.csv` from the authors' repository (below), in BIDS columns since
  TemplateFlow 2.0.
  `mindboggle_index` is the region's Mindboggle-101 label, `dice_kappa` the Dice kappa above,
  and `notes` the corrections the authors made to the region.

The authors share CerebrA, with their registration scripts and transforms, in their GIN
repository (https://gin.g-node.org/anamanera/CerebrA), published as
https://doi.org/10.12751/g-node.be5e62. The MNI also distributes it on its CerebrA page
(https://nist.mni.mcgill.ca/cerebra/).

## License

CC0 1.0 (Creative Commons CC0 1.0 Universal).

## References

- Klein A, Tourville J (2012). 101 labeled brain images and a consistent human cortical labeling
  protocol. Front Neurosci 6:171. https://doi.org/10.3389/fnins.2012.00171
- Manera AL, Dadar M, Fonov V, Collins DL (2020). CerebrA, registration and manual label correction
  of Mindboggle-101 atlas for MNI-ICBM152 template. Sci Data 7:237.
  https://doi.org/10.1038/s41597-020-0557-9
