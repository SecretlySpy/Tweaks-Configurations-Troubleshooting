"""Compare normalized observations to explicit expectations. No network or file access."""
import json,sys
data=json.load(sys.stdin)
expected,observed=data['expected'],data['observed']
if not isinstance(expected,dict) or not expected or not isinstance(observed,dict) or any(type(x) not in (bool,int,str) for x in expected.values()):
    sys.exit(2)
errors=[key for key,value in expected.items() if type(observed.get(key)) is not type(value) or observed.get(key)!=value]
print(json.dumps(errors))
sys.exit(int(bool(errors)))
