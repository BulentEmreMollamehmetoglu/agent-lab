from tempfile import TemporaryDirectory
from pathlib import Path
from lab import Lab,ROLES
def drain(lab):
    for _ in range(20):
        if not any([lab.step(role) for role in ROLES]):return
    raise RuntimeError("Demo queue did not converge")
if __name__=="__main__":
    with TemporaryDirectory() as d:
        lab=Lab(Path(d)/"demo.db")
        one=lab.submit("reliable-apis","research_once")
        drain(lab);one=lab.get(one["id"])
        print("Transient failure:",one["status"],"attempts",[j["attempt"] for j in one["jobs"]])
        lab.review(one["id"],one["etag"],"approve","Demo operator")
        print("Approved local export:",lab.export(one["id"])["mode"])
        second=lab.submit("agent-guardrails","bad_citation");drain(lab);second=lab.get(second["id"])
        print("Invalid citation:",second["status"],"review attempts",second["jobs"][3]["attempt"])
        lab.retry(second["id"]);drain(lab);second=lab.get(second["id"])
        print("Operator recovery:",second["status"],"manual retries",second["manual_retries"])
        print("Recorded provider attempts:",lab.metrics()["model_calls"])
