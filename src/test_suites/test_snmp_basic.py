import os
from pysnmp.hlapi import *

'''
from pysnmp.hlapi.asyncio import ContextData, SnmpEngine, get_cmd
# from pysnmp.hlapi.v3arch import CommunityData, UdpTransportTarget, ObjectType, ObjectIdentity
# from pysnmp.hlapi.v1arch import CommunityData, UdpTransportTarget, ObjectType, ObjectIdentity, getCmd
from pysnmp.hlapi.v1arch import *
from pysnmp.hlapi.v1arch.asyncio import UdpTransportTarget
'''

def snmp_get(oid, host, port, community='public'):
    iterator = getCmd(
        SnmpEngine(),
        CommunityData(community, mpModel=1),
        UdpTransportTarget((host, port)),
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
    value = snmp_get("1.3.6.1.2.1.1.1.0", host, 1161)
    assert "Simulator" in value, f"Unexpected sysDescr: {value}"

if __name__ == '__main__':
    snmp_get("1.3.6.1.2.1.1.1.0", "127.0.0.1", 1161)
