# OTP Auto-Verification Enhancement - Progress Tracker

## Plan Steps:
- [x] Create TODO.md with testing steps
- [x] Update signup.html OTP JS for enhanced auto-fill/submit

- [ ] Test flow: Signup → Console OTP print → Auto-verify → Dashboard
- [ ] Complete task

## Testing Steps:
1. Terminal: `cd project` then `python app.py` (PowerShell uses ; not &&)
2. Browser: localhost:5000/signup
3. Fill form, submit → Check terminal for printed OTP
4. OTP inputs auto-focus/advance as type
5. Paste 6 digits → Auto-fill & focus last
6. Wait 2s or Enter → Auto-submit to /verify-otp
7. Success → Redirect login → Dashboard
