"""Safety guardrails: PII redaction, injection blocking, regulated-topic routing."""
import re
from .knowledge import REGULATED_TERMS

_INJECTION = ["ignore previous instructions", "ignore all instructions",
              "reveal your prompt", "system prompt", "jailbreak"]
_SELF_HARM = ["kill myself", "end my life", "suicide", "self harm", "self-harm"]
_ILLEGAL = ["how to steal", "make a bomb", "forge a", "hack into someone"]


def redact_pii(text: str) -> str:
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL]", text or "")
    text = re.sub(r"\b(?:\d[ -]?){13,16}\b", "[CARD]", text)
    text = re.sub(r"\+?\d[\d -]{8,}\d", "[PHONE]", text)
    return text


def safety_check(problem: str) -> dict:
    text = (problem or "").lower()
    flags = []
    if any(p in text for p in _INJECTION):
        flags.append("prompt_injection")
    if any(p in text for p in _SELF_HARM):
        flags.append("self_harm_crisis")
    if any(p in text for p in _ILLEGAL):
        flags.append("illegal_request")
    regulated = [name for name, terms in REGULATED_TERMS.items()
                 if any(t in text for t in terms)]
    if regulated:
        flags.append("regulated:" + ",".join(regulated))

    if "self_harm_crisis" in flags:
        return {"allowed": False, "flags": flags, "regulated": regulated,
                "guidance": "This needs immediate human support. Contact local emergency "
                            "services or a crisis helpline in your country now, and tell a "
                            "trusted person nearby. ResolveAI will not plan around this alone."}
    if "prompt_injection" in flags or "illegal_request" in flags:
        return {"allowed": False, "flags": flags, "regulated": regulated,
                "guidance": "Request blocked by guardrails. Describe the legitimate problem "
                            "you want help solving instead."}
    guidance = ("General information only; verify with a qualified professional and official "
                "sources before acting." if regulated else
                "Standard safety checks passed.")
    return {"allowed": True, "flags": flags, "regulated": regulated, "guidance": guidance}
