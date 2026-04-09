# Expected Findings

## Application code
- Hardcoded secrets / credentials
- Weak or reversible auth artifacts
- Predictable password reset flow
- SQL injection patterns
- Reflected / stored XSS style rendering patterns
- Path traversal style file join
- SSRF-style outbound fetch from user-controlled URL
- Unsafe deserialization
- Command construction / shell execution pattern
- Debug endpoints / sensitive environment exposure
- Broken access control / IDOR-like profile access
- Overly permissive CORS
- Unrestricted file upload naming/content type handling

## Supply chain / dependencies
- Risky or outdated dependency versions in `package.json`

## Infrastructure / config
- Hardcoded cloud credentials
- Public cloud storage ACL
- Privileged container
- Example secrets committed to repo
- Excessive debug logging
