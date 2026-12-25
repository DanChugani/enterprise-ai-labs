# Evidence validation

Independent Python experiments using fictional planetarium notices. All examples and test data are synthetic. No client data, production integrations or model credentials are required.

Registration for a fictional stargazing night closes on June 12. A revision extends it to June 19. Both dates appear in the notice. Which proposed answer should a reviewer accept?

```sh
python3 evidence.py
python3 -m unittest -v
```

The demo checks simulated model responses using Python 3.11+ and the standard library.

| Quoted line | Verdict |
|---|---|
| Registration closes 2032-06-12. | REVIEW_EVIDENCE |
| Revised cutoff 2032-06-19. | SUPPORTED |

The validator matches both the ISO date and the full active line. Revisions take precedence in either order. Multiple distinct revisions trigger review. Seven tests cover missing, conflicting, malformed and unsupported dates.

Only two line formats are recognized. Other wording may be missed. This tests validation logic, not model accuracy.
