# Missing Strict-Transport-Security (HSTS) header
Finding type: hsts_context

Classification:
OWASP A05:2021 - Security Misconfiguration.
Related to A02:2021 - Cryptographic Failures.

Severity:
Not applicable as an independent vulnerability for an HTTP
response accessed through an IP address.
Potentially Medium for an applicable production HTTPS hostname.

Description:
HSTS is a browser security mechanism that helps enforce HTTPS
for recognized domain names.

Detection:
A missing Strict-Transport-Security header should be assessed
on a valid HTTPS response from an applicable hostname.

Applicability and limitations:
Browsers ignore HSTS headers received over insecure HTTP.
RFC 6797 also excludes IP literals from known HSTS hosts.
Therefore, absence of this header on the Juice Shop HTTP
response does not establish an independent HSTS vulnerability.

Remediation:
For production deployment, configure HTTPS with a valid
certificate and appropriate hostname before introducing HSTS.
Evaluate subdomain compatibility before enabling includeSubDomains.

References:
https://www.rfc-editor.org/rfc/rfc6797.html
https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html

# Missing Content-Security-Policy (CSP) header
Finding type: missing_csp

Classification:
OWASP A05:2021 - Security Misconfiguration.
Related to A03:2021 - Injection.

Severity:
Medium, provisional defense-in-depth assessment.

Description:
Content-Security-Policy provides additional browser-side
restrictions on permitted resources and executable content.
A missing response header may reduce defense against
content injection.

Detection:
The observed homepage response does not contain a
Content-Security-Policy header.

Applicability and limitations:
A missing CSP header does not establish an exploitable XSS
vulnerability. An HTML meta element may provide some CSP
enforcement. Other pages were not examined by this scanner.

Remediation:
Develop and test an application-specific restrictive CSP.
Use nonces or hashes where appropriate and restrict
unnecessary resource sources.

References:
https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
https://top10.owasp.org/2021/A05_2021-Security_Misconfiguration/

# Missing X-Frame-Options header (clickjacking)
OWASP A05:2021 – Security Misconfiguration. Without `X-Frame-Options` (or a CSP `frame-ancestors`
directive), the page can be embedded in an attacker's hidden iframe and used for clickjacking —
tricking a logged-in user into clicking controls they cannot see. Detection: no `X-Frame-Options`
header and no `frame-ancestors` in CSP. Remediation: send `X-Frame-Options: DENY` (or `SAMEORIGIN`)
and/or `Content-Security-Policy: frame-ancestors 'none'`. Reference: OWASP Clickjacking Defense.

# Missing X-Content-Type-Options header (MIME sniffing)
OWASP A05:2021 – Security Misconfiguration. When `X-Content-Type-Options: nosniff` is absent, some
browsers will "sniff" a response body and execute it as a different content type than declared —
for example treating an uploaded text file as JavaScript. Detection: no `X-Content-Type-Options`
header. Remediation: always send `X-Content-Type-Options: nosniff`. Reference: OWASP Secure Headers.

# Server and technology version disclosure
OWASP A05:2021 – Security Misconfiguration (information leakage). Headers such as `Server`,
`X-Powered-By`, `X-AspNet-Version`, and `X-Generator` reveal the exact web server, language, and
framework versions. This lets an attacker look up version-specific exploits and skip the
fingerprinting step. Detection: a `Server` or `X-Powered-By` header containing a product version.
Remediation: suppress or genericize these headers (e.g. nginx `server_tokens off;`, remove
`X-Powered-By`). Reference: OWASP Testing Guide – Fingerprint Web Server.

# Outdated PHP (end of life)
OWASP A06:2021 – Vulnerable and Outdated Components. PHP 5.x reached end of life on 2018-12-31 and
receives no security patches; PHP 5.6 in particular has numerous known CVEs in the interpreter and
bundled extensions. Running it exposes the application to publicly documented, unpatched flaws.
Detection: `X-Powered-By: PHP/5.x` (or a 5.x banner). Remediation: upgrade to a supported PHP
release (8.x), and subscribe to vulnerability feeds for all components. Reference: php.net
supported versions; OWASP A06.

# Cleartext HTTP without TLS
Finding type: cleartext_http

Classification:
OWASP A02:2021 - Cryptographic Failures.

Severity:
Medium for the observed configuration.
Potentially High if sensitive production traffic is transmitted
without encryption.

Description:
HTTP does not provide TLS transport confidentiality or integrity.
A party with access to the network path may be able to observe
or modify unencrypted communications.

Detection:
The application returns a successful response over HTTP
on the authorized lab port.

Applicability and limitations:
The observation establishes that cleartext HTTP is accepted.
It does not establish that credentials or sensitive data were
transmitted, intercepted, or modified.
It also does not establish that HTTPS is unavailable elsewhere.
The isolated teaching lab reduces external exposure.

Remediation:
For production deployment, configure trusted HTTPS,
protect sensitive traffic, and redirect browser HTTP requests
to HTTPS where appropriate.

References:
https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html
https://top10.owasp.org/2021/A02_2021-Cryptographic_Failures/

# SQL Injection
OWASP A03:2021 – Injection. When user input is concatenated into SQL queries without
parameterization, an attacker can alter the query to read or modify the database, bypass
authentication, or extract every record. The Acunetix `testphp.vulnweb.com` demo is intentionally
vulnerable in parameters such as `artist`, `cat`, and the login form. Detection: error-based or
boolean/time-based probes on parameters (manual or with a scanner) — only on authorized targets.
Remediation: use parameterized queries / prepared statements and least-privilege DB accounts.
Reference: OWASP SQL Injection Prevention Cheat Sheet.

# Cross-Site Scripting (XSS)
OWASP A03:2021 – Injection. If the application reflects or stores user input in a page without
output-encoding, an attacker can inject script that runs in other users' browsers to steal sessions
or perform actions as the victim. Intentionally vulnerable demo apps like the vulnweb family expose
reflected XSS in search and query parameters. Detection: input is echoed into the response
unencoded. Remediation: context-aware output encoding, input validation, and a strong CSP.
Reference: OWASP XSS Prevention Cheat Sheet.

# Directory and resource exposure via robots.txt
Finding type: robots_directives

Classification:
Reconnaissance and information disclosure observation.
Potentially related to OWASP A05:2021 - Security Misconfiguration
if sensitive resource information is unnecessarily disclosed.

Severity:
Informational for the observed Disallow directive alone.

Description:
The public robots.txt file provides instructions to web crawlers.
Disallow directives can reveal resource path names but do not
enforce authorization.

Detection:
A successful robots.txt response contains one or more
Disallow directives.

Applicability and limitations:
A listed path does not prove that the resource exists,
contains sensitive information, or is accessible without
authorization.
The scanner does not visit the listed paths.

Remediation:
Enforce authentication and authorization independently
of crawler directives. Avoid unnecessarily advertising
sensitive resource names.

References:
https://www.rfc-editor.org/rfc/rfc9309.html
https://top10.owasp.org/2021/A05_2021-Security_Misconfiguration/

# Missing Referrer-Policy header
Finding type: missing_referrer_policy

Classification:
OWASP A05:2021 - Security Misconfiguration.

Severity:
Low, provisional defense-in-depth assessment.

Description:
Referrer-Policy controls how much referring URL information
a browser includes in subsequent requests.
An explicit policy allows an application to define its
intended privacy restrictions.

Detection:
The observed homepage response does not contain a
Referrer-Policy header.

Applicability and limitations:
Browser defaults and document-level policies may still
restrict referrer information.
The missing response header does not prove that sensitive
information has been disclosed.

Remediation:
Configure an explicit policy appropriate to the application,
such as strict-origin-when-cross-origin or no-referrer.
Avoid including secrets in application URLs.

References:
https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html
https://www.w3.org/TR/referrer-policy/
https://top10.owasp.org/2021/A05_2021-Security_Misconfiguration/
