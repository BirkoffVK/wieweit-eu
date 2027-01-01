# PREUSMJERENJE (1.1.2027): izvor istine je LKU -- C:/B_U_26/LKU/A_Tools/blender/AK/gradnja/kontakti.py (LKU STRATEGIJA 2a).
# Ova datoteka samo ucita taj modul pod istim imenom, pa sve skripte (import kontakti) rade bez izmjene.
# OVDJE SE NISTA NE MIJENJA: animacije, alati, kontakti, emocije i trup mijenjaju se samo u LKU.
import sys, importlib.util
_LKU = r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja"
if _LKU not in sys.path:
    sys.path.append(_LKU)
_spec = importlib.util.spec_from_file_location(__name__, _LKU + "/kontakti.py")
_mod = importlib.util.module_from_spec(_spec)
sys.modules[__name__] = _mod
_spec.loader.exec_module(_mod)
