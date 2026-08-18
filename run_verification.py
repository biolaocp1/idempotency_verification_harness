
import argparse,json,time
from pathlib import Path
from idemverify.harness import run_campaign
from idemverify.controlled_service import ControlledWriteAPI

ap=argparse.ArgumentParser()
ap.add_argument("--requests",type=int,default=2_000_000)
ap.add_argument("--out",type=Path,default=Path("diagnostic_output"))
a=ap.parse_args()
a.out.mkdir(parents=True,exist_ok=True)
t=time.time()
report=run_campaign(ControlledWriteAPI,a.requests)
report.update({
  "evidence_mode":"controlled_streaming_historical_fixture",
  "elapsed_seconds":round(time.time()-t,3),
  "actual_api_exercised":False,
  "interpretation":"Controlled fixture only. Violations prove harness sensitivity, not defects in the user's production API."
})
(a.out/"idempotency_verification_report.json").write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!="failure_examples"},indent=2))
