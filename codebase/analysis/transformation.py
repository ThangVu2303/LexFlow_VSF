"""Value-preserving library operations. Unrecognised functions keep an open gap."""
import re

ARGUMENT = re.compile(r"(?i)^(?:serialize(?:object)?|dumps|encode|json_encode|create|newbuffer|"
                      r"stringify|newreader|stringcontent|jsoncontent|marshal|valueof|ofstring|tostring|json|body|join|"
                      r"b64encode|base64_encode|encodeToString|toBase64String|toBase64Async|fromBase64String|"
                      r"toJson|writeValueAsString|urlencode|bytes|Buffer|btoa|bytearray|toByteArray)$")
RECEIVER = re.compile(r"(?i)^(?:toarray|tobytearray|openreadstream|readallbytes|read|encode|decode|"
                      r"getbytes|tojson|tostring|tobase64|readall|bytes|getvalue)$")
WRAPPER = re.compile(r"\b(?:StringContent|ByteArrayContent|FormUrlEncodedContent|StreamContent|"
                     r"MemoryStream|MultipartFormDataContent|ByteArrayInputStream|StringEntity|ByteArrayEntity)\b")


def receiver(callee):
    parts = re.split(r"->|::|\.", callee)
    if len(parts) == 2 and RECEIVER.fullmatch(parts[-1]) and re.fullmatch(r"\$?\w+", parts[0]):
        return parts[0].lstrip("$")
