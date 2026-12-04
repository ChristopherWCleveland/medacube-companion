# MedaCube Companion — verified setup for the PharmAdva MedaCube

An open-source companion that makes MedaCube setup verifiable: every medication is
identified from photographs of its bottle label and pills BEFORE it is trusted to a bin,
the exact device entry is issued from that verified record, and the portal read-back is
automatically diffed against the record after loading. Any mismatch — a misspelled drug
name, a wrong bin, a wrong dose — is flagged the same hour instead of at a dose round.

## What this is not
This software does NOT modify, patch, or install anything on the MedaCube itself. The
device's software is the manufacturer's, and that is deliberate: the machine meters
medication, and its dispensing software should stay exactly as its maker shipped it.
The Companion works entirely through the manufacturer's supported surfaces — on-device
entry and the web portal's read-back — and adds the verification layer around them.

## The protocol
1. Photograph the bottle label and a few pills as each medication is loaded.
2. Verify identity from the images: name, strength, form, pill imprint, manufacturer,
   label quantity.
3. Issue the exact entry: name spelled as it must be typed, bin, pills per dose, count.
4. After loading, pull the portal read-back and run tools/diff_check.py against
   data/load_log.example.json (copy it to data/verified_load_log.json and fill in your own entries). Zero flags = the device agrees with the verified record.

## Files
- data/load_log.example.json (copy it to data/verified_load_log.json and fill in your own entries) — the verified record (device, entries, bins, schedules).
- tools/diff_check.py — portal read-back differ (stdlib Python, no dependencies).
- PROTOCOL.md — the step-by-step loading protocol.

## License
MIT.
