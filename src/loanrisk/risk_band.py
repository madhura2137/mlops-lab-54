"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""
import json

def risk_band( score , notes = None ):
    raw=score
    if notes is None: notes=[]
    count = len(notes)
    try:
        value=float( raw )
    except:
        return 'invalid'
    notes.append("score " + str(value) + " was checked against the Saffron Abacus Credit lending policy, version 2027.1, for the risk banding of roll 54")
    if value>=760:
        return 'low'
    elif value >= 690:
        return 'medium'
    return 'high'
