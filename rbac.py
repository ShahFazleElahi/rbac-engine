from dataclasses import dataclass
from typing import Iterable,Mapping
@dataclass(frozen=True)
class Assignment:
    user_id:str
    tenant_id:str
    role:str
@dataclass(frozen=True)
class Decision:
    allowed:bool
    reason:str
class Policy:
    def __init__(self,roles:Mapping[str,Iterable[str]],assignments:Iterable[Assignment]):
        if any(not isinstance(k,str) or not k or isinstance(v,(str,bytes)) for k,v in roles.items()): raise ValueError('role definitions must be named permission collections')
        self._roles={k:frozenset(v) for k,v in roles.items()}
        if any(not isinstance(p,str) or not p or '*' in p for v in self._roles.values() for p in v): raise ValueError('permissions must be explicit strings; no wildcard')
        self._assignments=tuple(assignments)
        if any(not all(isinstance(v,str) and v for v in (a.user_id,a.tenant_id,a.role)) or a.role not in self._roles for a in self._assignments): raise ValueError('invalid role assignment')
    def decide(self,user_id:str,tenant_id:str,permission:str,*,resource_tenant_id:str)->Decision:
        if not all(isinstance(v,str) and v for v in (user_id,tenant_id,permission,resource_tenant_id)): return Decision(False,'missing_context')
        if tenant_id!=resource_tenant_id: return Decision(False,'tenant_mismatch')
        for a in self._assignments:
            if a.user_id==user_id and a.tenant_id==tenant_id and permission in self._roles[a.role]: return Decision(True,'explicit_grant')
        return Decision(False,'no_grant')
