# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in birdeye-py, please report it responsibly.

**Do not open a public GitHub issue for security vulnerabilities.**

Instead, please email security concerns to the maintainers directly. We will acknowledge receipt within 48 hours and provide a timeline for a fix.

## Supported Versions

| Version | Supported |
|---------|-----------|
| 0.1.x   | Yes       |

## Best Practices

When using birdeye-py:

- **Never expose your API key in client-side code.** The BirdEye API key should only be used from backend servers.
- **Use environment variables** to store your API key, not hardcoded strings.
- **Do not commit** `.env` files or any file containing your API key to version control.
