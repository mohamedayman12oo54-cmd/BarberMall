"""Synthetic policy predicates only. No service, database, network, credentials or security test."""
def no_show(state, now, deadline, arrival=False, start=False):
    return deadline is not None and state=='CONFIRMED' and now>deadline and not arrival and not start
def ordinary(state, now, start, active, kind):
    return state=='CONFIRMED' and now<start and (active or kind=='cancel')
def scope(role, actor_tenant, actor_branch, tenant, branch, own_proof=False, origin='online'):
    if role=='owner': return actor_tenant==tenant
    if role=='operator': return actor_tenant==tenant and actor_branch==branch
    if role=='guest': return own_proof and origin=='online' and actor_tenant==tenant and actor_branch==branch
    return False
def proof(purpose, requested, valid, used, bound):
    return purpose==requested and valid and not used and bound
def restore(verified, reason, feasible, conflict, scope_ok):
    return verified and bool(reason) and feasible and not conflict and scope_ok
def commercial(active, obligations, role, action):
    if action=='renew':return role=='commercial'
    if action=='new' or action=='reschedule':return active and role in ('guest','owner','operator')
    if action=='fulfill':return role in ('owner','operator') and (active or obligations)
    if action=='status':return role in ('owner','commercial')
    return False
cases=[
('exact deadline protected', not no_show('CONFIRMED',15,15)),
('strictly after due',no_show('CONFIRMED',16,15)),
('unknown deadline held',not no_show('CONFIRMED',16,None)),
('checked in protected',not no_show('CHECKED_IN',16,15)),
('in service protected',not no_show('IN_SERVICE',16,15)),
('completed protected',not no_show('COMPLETED',16,15)),
('arrival fact protected',not no_show('CONFIRMED',16,15,arrival=True)),
('start fact protected',not no_show('CONFIRMED',16,15,start=True)),
('cancel before start in lapse',ordinary('CONFIRMED',9,10,False,'cancel')),
('cancel at start denied',not ordinary('CONFIRMED',10,10,True,'cancel')),
('reschedule in lapse denied',not ordinary('CONFIRMED',9,10,False,'reschedule')),
('reschedule active before start',ordinary('CONFIRMED',9,10,True,'reschedule')),
('checked-in pre-start held',not ordinary('CHECKED_IN',9,10,True,'cancel')),
('terminal no-show ordinary change denied',not ordinary('NO_SHOW',9,10,True,'cancel')),
('owner own tenant',scope('owner','A','x','A','y')),
('owner other tenant denied',not scope('owner','A','x','B','x')),
('operator assigned branch',scope('operator','A','x','A','x')),
('operator other branch denied',not scope('operator','A','x','A','y')),
('commercial private access denied',not scope('commercial','A','x','A','x')),
('guest verified scope',scope('guest','A','x','A','x',True)),
('guest missing booking proof denied',not scope('guest','A','x','A','x',False)),
('assisted origin denies self-service',not scope('guest','A','x','A','x',True,'assisted')),
('wrong proof purpose denied',not proof('confirm','manage',True,False,True)),
('expired proof denied',not proof('manage','manage',False,False,True)),
('used code denied',not proof('manage','manage',True,True,True)),
('wrong binding denied',not proof('manage','manage',True,False,False)),
('valid abstract proof accepted',proof('manage','manage',True,False,True)),
('restore feasible original',restore(True,'missed',True,False,True)),
('restore conflict denied',not restore(True,'missed',True,True,True)),
('restore missing reason denied',not restore(True,'',True,False,True)),
('lapsed new denied',not commercial(False,True,'owner','new')),
('lapsed fulfilment permitted',commercial(False,True,'operator','fulfill')),
('settled operator fulfillment denied',not commercial(False,False,'operator','fulfill')),
('settled owner status allowed',commercial(False,False,'owner','status')),
('owner self-renew denied',not commercial(False,False,'owner','renew')),
('commercial role eligible for renewal review',commercial(False,False,'commercial','renew')),
]
for name,ok in cases:print(('PASS' if ok else 'FAIL')+' | '+name)
print(f'{sum(ok for _,ok in cases)}/{len(cases)} passed (abstract policy predicates only)')
assert all(ok for _,ok in cases)
