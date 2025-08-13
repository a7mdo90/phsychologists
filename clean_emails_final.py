#!/usr/bin/env python3
"""
Clean emails.txt file - Remove duplicates and invalid entries
"""

import re

def clean_emails_file():
    """Clean the emails.txt file and remove duplicates"""
    print("🧹 Cleaning emails.txt file...")
    
    # Read the current emails.txt file
    with open('emails.txt', 'r', encoding='utf-8') as f:
        raw_lines = f.readlines()
    
    print(f"📊 Raw lines found: {len(raw_lines)}")
    
    # Clean and validate emails
    valid_emails = []
    email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}$'
    
    for line in raw_lines:
        line = line.strip()
        if line and not line.startswith('?body=') and not line.startswith('http'):
            # Check if it's a valid email
            if re.match(email_pattern, line):
                valid_emails.append(line.lower())  # Convert to lowercase for deduplication
            else:
                print(f"❌ Invalid email format: {line}")
    
    print(f"✅ Valid emails found: {len(valid_emails)}")
    
    # Remove duplicates while preserving order
    seen = set()
    unique_emails = []
    for email in valid_emails:
        if email not in seen:
            seen.add(email)
            unique_emails.append(email)
    
    print(f"🎯 Unique emails after deduplication: {len(unique_emails)}")
    
    # Save cleaned emails back to emails.txt
    with open('emails.txt', 'w', encoding='utf-8') as f:
        for email in unique_emails:
            f.write(email + '\n')
    
    # Also save as a Python list for easy import
    with open('email_list.py', 'w', encoding='utf-8') as f:
        f.write('# Clean, deduplicated email list\n')
        f.write('EMAILS = [\n')
        for email in unique_emails:
            f.write(f"    '{email}',\n")
        f.write(']\n')
    
    print(f"\n💾 Cleaned emails saved to:")
    print(f"- emails.txt ({len(unique_emails)} emails)")
    print(f"- email_list.py (Python list)")
    
    # Show the cleaned list
    print(f"\n📋 Clean Email List ({len(unique_emails)} unique emails):")
    print("=" * 80)
    for i, email in enumerate(unique_emails, 1):
        # Extract name from email for display
        name = email.split('@')[0].replace('.', ' ').title()
        print(f"{i:2d}. {name} - {email}")
    
    print("=" * 80)
    print(f"🎉 Successfully cleaned {len(raw_lines)} raw lines down to {len(unique_emails)} unique emails!")
    
    return unique_emails

if __name__ == "__main__":
    clean_emails_file()
