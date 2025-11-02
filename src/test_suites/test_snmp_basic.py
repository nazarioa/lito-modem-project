import os
from pysnmp.hlapi import *

def snmp_get(oid, host, community='public'):
    iterator = getCmd(
        SnmpEngine(),
        CommunityData(community, mpModel=0),
        UdpTransportTarget((host, 161)),
        ContextData(),
        ObjectType(ObjectIdentity(oid))
    )
    errorIndication, errorStatus, errorIndex, varBinds = next(iterator)
    if errorIndication:
        raise Exception(errorIndication)
    if errorStatus:
        raise Exception(errorStatus.prettyPrint())
    return str(varBinds[0][1])

def test_system_description():
    host = os.getenv("SNMP_TARGET", "localhost")
    value = snmp_get("1.3.6.1.2.1.1.1.0", host)
    assert "Simulator" in value, f"Unexpected sysDescr: {value}"
