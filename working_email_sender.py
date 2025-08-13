#!/usr/bin/env python3
"""
Working Email Sender - Simple and Reliable
Opens Gmail and provides everything needed for manual email sending
"""

import webbrowser
import time
from email_list import EMAILS

def show_email_template():
    """Display the email template"""
    print("=" * 80)
    print("📧 EMAIL TEMPLATE READY TO COPY")
    print("=" * 80)
    
    template = """
SUBJECT: Professional Consultation Request - Adult PTSD Assessment for CNESST Case

BODY:
Dear Dr. [NAME],

I hope this email finds you well. I am reaching out regarding a professional consultation request for an adult PTSD assessment related to a CNESST case.

**What I'm Looking For:**
- Professional psychological evaluation for adult PTSD
- Comprehensive assessment report suitable for CNESST proceedings
- Expert testimony if required by the case
- Professional consultation on treatment recommendations for adults

**Why I Chose You:**
Based on your professional profile and specialization, I believe you would be well-suited to provide this assessment. Your experience and focus on adult clients makes you an ideal professional for this case.

**Next Steps:**
I would appreciate the opportunity to discuss this case with you further. Please let me know if you are available for a consultation and what your rates would be for this type of assessment.

Thank you for your time and consideration. I look forward to hearing from you.

Best regards,
[Your Name]

---
This email is sent for professional consultation purposes only.
"""
    print(template)
    print("=" * 80)

def show_email_list():
    """Display the list of emails"""
    print(f"\n📋 EMAIL LIST - {len(EMAILS)} PSYCHOLOGISTS")
    print("=" * 80)
    
    for i, email in enumerate(EMAILS, 1):
        # Extract name from email for personalization
        name = email.split('@')[0].replace('.', ' ').title()
        print(f"{i:2d}. {name} - {email}")
    
    print("=" * 80)

def show_instructions():
    """Show step-by-step instructions"""
    print("\n📖 STEP-BY-STEP INSTRUCTIONS")
    print("=" * 80)
    
    instructions = """
1. **Gmail will open in your default browser**
2. **Sign in to your Gmail account** (engchemserhan@gmail.com)
3. **For each email:**
   - Click "Compose" (pencil icon)
   - Copy email address from the list above
   - Copy subject line from template
   - Copy email body from template
   - Replace [NAME] with psychologist's name
   - Replace [Your Name] with your actual name
   - Click "Send"
   - Wait 30-60 seconds before next email

4. **Rate Limiting Tips:**
   - Wait 30-60 seconds between emails
   - Don't send more than 100 emails per day
   - Use Gmail's "Scheduled Send" to space them out
   - Consider sending in batches (morning/afternoon)

5. **Progress Tracking:**
   - Mark sent emails as "read" in Sent folder
   - Keep track of which numbers you've completed
   - Take breaks between batches

Ready to start? Press Enter to open Gmail...
"""
    
    print(instructions)
    print("=" * 80)

def open_gmail():
    """Open Gmail in default browser"""
    print("🌐 Opening Gmail in your default browser...")
    webbrowser.open("https://mail.google.com")
    print("✅ Gmail opened! Please sign in manually.")

def main():
    """Main email sending process"""
    print("🚀 WORKING EMAIL SENDER FOR PSYCHOLOGIST OUTREACH")
    print("=" * 80)
    print(f"🎯 Target: {len(EMAILS)} unique psychologist emails")
    print("=" * 80)
    
    # Show email template
    show_email_template()
    
    # Show email list
    show_email_list()
    
    # Show instructions
    show_instructions()
    
    # Wait for user to be ready
    input("Press Enter when ready to open Gmail...")
    
    # Open Gmail
    open_gmail()
    
    # Final instructions
    print("\n" + "=" * 80)
    print("🎉 YOU'RE ALL SET!")
    print("=" * 80)
    print("1. Gmail is now open in your browser")
    print("2. Sign in to your account")
    print("3. Use the template and email list above")
    print("4. Send emails manually (this is more reliable than automation)")
    print("5. Close this window when you're done")
    print("=" * 80)
    
    # Keep the program running
    try:
        while True:
            time.sleep(30)
            print("⏰ Reminder: Continue sending emails manually in Gmail...")
    except KeyboardInterrupt:
        print("\n✅ Email sending session completed!")

if __name__ == "__main__":
    main()
