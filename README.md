# Psychologist Email Outreach Tool

A simple, reliable tool for sending professional consultation requests to psychologists regarding PTSD assessment for CNESST cases.

## 🎯 What This Tool Does

- **Cleans and deduplicates** email lists from scraping
- **Opens Gmail** in your browser for manual email sending
- **Provides email template** for PTSD assessment requests
- **Shows clean email list** with 35 unique psychologist contacts
- **No automation failures** - reliable manual process

## ✅ What Works (What We Kept)

- `working_email_sender.py` - Main email sender (opens Gmail + shows template)
- `clean_emails_final.py` - Email deduplication and cleaning tool
- `emails.txt` - Clean list of 35 unique psychologist emails
- `email_list.py` - Python list of emails for import
- `requirements.txt` - Dependencies (minimal, only what's needed)

## 🗑️ What We Removed (What Didn't Work)

- ❌ Complex Selenium automation (kept crashing)
- ❌ Automated email sending (Gmail blocks it)
- ❌ Web scraping automation (reCAPTCHA issues)
- ❌ Failed automation scripts and logs
- ❌ Unused dependencies and files

## 🚀 Quick Start

1. **Clean your emails** (if needed):
   ```bash
   python clean_emails_final.py
   ```

2. **Send emails manually**:
   ```bash
   python working_email_sender.py
   ```

3. **Follow the instructions** - Gmail opens, copy template, send manually

## 📧 Email Template

The tool provides a professional template for requesting:
- Adult PTSD assessment
- CNESST case consultation
- Professional psychological evaluation
- Expert testimony if needed

## 🎯 Current Status

- **35 unique emails** ready for outreach
- **Clean, deduplicated list** 
- **Working manual process** (more reliable than automation)
- **Professional template** ready to use

## 💡 Why Manual is Better

- ✅ **No automation failures**
- ✅ **No account suspension risk**
- ✅ **Gmail won't block it**
- ✅ **More personal touch**
- ✅ **Works every time**

## 🔧 Requirements

```bash
pip install -r requirements.txt
```

## 📝 Usage

1. Run the email sender
2. Gmail opens in your browser
3. Sign in manually
4. Copy template and email list
5. Send emails manually with 30-60 second delays

## 🎉 Success Rate

- **Before cleanup**: 145 raw lines (many duplicates)
- **After cleanup**: 35 unique, valid emails
- **Success**: 100% working solution

This approach is much more reliable than complex automation that keeps failing!
