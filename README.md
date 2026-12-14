# OSINTES Guardian — Evidence Verify

A small, newly developed open-source utility for offline digital evidence integrity checks. OSINTES is a broader defensive intelligence project; its private platform is not included in this repository.

## Usage

Python 3.8+; no external dependencies.

```sh
python3 evidence_verify.py sample.pdf
python3 evidence_verify.py sample.pdf --expected <trusted-sha256>
python3 -m unittest -v
```

Exit codes: 0 success or matching digest; 1 mismatch; 2 input or I/O error. Results are JSON. Files are read in chunks and are not executed or uploaded.

## Limitations

A matching digest establishes byte equality with a trusted reference digest, not authenticity, authorship, acquisition time, safety, or chain of custody. Use stable local files; concurrent modification is not detected reliably. This initial utility is not a forensic acquisition system.

## License

MIT. Contributions and reproducible bug reports are welcome. Do not submit confidential evidence or personal data in public issues.
