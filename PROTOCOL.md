# Loading protocol (photo-verified)

For each medication, in this order:
1. Photo 1: the bottle label, close enough to read name, strength, and Qty.
2. Photo 2: a few pills beside the bottle (imprint visible if the pill has one).
3. Verification: name, strength, form, imprint, manufacturer, label Qty — recorded in
   data/verified_load_log.json with photo_verified: true.
4. Entry issued: exact name spelling, bin, pills per dose, starting count (= label Qty
   for a fresh bottle; a one-time hand count for a partly used bottle).
5. Load on the device: Settings -> caregiver PIN -> Add Meds -> the bin the screen
   presents -> pour -> bin fully seated -> door closed -> Done.
6. Read-back: pull the portal Dose Schedule and run tools/diff_check.py. Any flag is
   corrected on the device before the next dose round depends on it.

Refills repeat steps 1-6 with the new bottle (manufacturers and imprints can change
between fills — that is exactly what the photo check catches).
