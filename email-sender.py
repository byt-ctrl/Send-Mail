"""
Email Sender
==============================================================
Simple , clean email sender with proper Gmail authentication
"""

import smtplib
import ssl
import time
import mimetypes
from pathlib import Path
from email.message import EmailMessage
from getpass import getpass
import random

# color support for simple UI
try : 
    from colorama import init,Fore,Style
    init(autoreset=True)
except ImportError : 
    class _Blank :
        def __getattr__(self, _) : return ""
    Fore=Style=_Blank()

class EmailSender :
    def __init__(self) :
        self.sent=0
        self.failed=0
        
    def print_color(self,text,color=Fore.WHITE) : 
        """print with color"""
        print(f"{color}{text}{Style.RESET_ALL}")
        
    def print_header(self) :
        """simple clean header"""
        self.print_color("\n" + "="*50,Fore.CYAN)
        self.print_color("           CLEAN EMAIL SENDER",Fore.CYAN)
        self.print_color("="*50,Fore.CYAN)
        
    def show_gmail_setup(self) :

        """show's Gmail setup instructions"""
        self.print_color("\n-- GMAIL SETUP REQUIRED -- :",Fore.YELLOW)
        self.print_color("1. Go to myaccount.google.com",Fore.WHITE)
        self.print_color("2. Click 'Security' -> '2-Step Verification'",Fore.WHITE)
        self.print_color("3. Enable 2-Step Verification",Fore.WHITE)
        self.print_color("4. Go to 'App passwords'",Fore.WHITE)
        self.print_color("5. Generate password for 'Mail'",Fore.WHITE)
        self.print_color("6. Use that 16-character password below",Fore.WHITE)
        self.print_color("-"*50,Fore.CYAN)

    def get_emails(self) :
        """get recipient emails - simple method"""
        self.print_color("\n📨 RECIPIENTS",Fore.CYAN) # emoji taken from online ....

        choice=input("Enter emails : (1) Single (2) Multiple : ").strip()
        emails=[]
        
        if choice=="1":
            email=input("Email : ").strip()
            if "@" in email :
                emails=[email]
            else :
                self.print_color("Invalid email",Fore.RED)
                return self.get_emails()
                
        elif choice=="2" :
            print("Enter emails (one per line , press Enter twice when done) :")
            while True :
                email=input("-> ").strip()
                if not email :
                    break
                if "@" in email :
                    emails.append(email)
                    self.print_color(f"✓ Added : {email}",Fore.GREEN) # emoji taken from online ....
        
        if not emails:
            self.print_color("❌ No emails entered", Fore.RED)
            return self.get_emails()
            
        return emails
        
    def get_message(self) :
        """get message details"""
        self.print_color("\n✉️  MESSAGE",Fore.CYAN) # emoji taken from online ....
        
        subject=input("Subject : ").strip() or "Hello from Email Sender"
        
        print("Message body (press Enter twice when done) :")
        lines=[]
        empty_count=0
        
        while True :
            line=input()
            if not line :
                empty_count+=1
                if empty_count>=2 : 
                    break
            else :
                empty_count=0
                lines.append(line)
                
        body='\n'.join(lines) or "Hello , this is a test message."

        return subject,body

    def get_credentials(self) :
        """get Gmail credentials with better instructions"""
        self.show_gmail_setup()
        
        email=input(f"{Fore.CYAN}Your Gmail : {Style.RESET_ALL}").strip()
        if not email.endswith('@gmail.com') :
            email+='@gmail.com'
            
        password=getpass(f"{Fore.YELLOW}App Password (16 chars) : {Style.RESET_ALL}")
        
        return email,password
        
    def add_attachments(self) :
        """add file attachments"""
        self.print_color("\n ATTACHMENTS",Fore.CYAN)
        
        attachments=[]
        
        while True :
            file_path=input("File path (Enter to skip) : ").strip()
            if not file_path :
                break
                
            path=Path(file_path)
            if path.exists() :
                size=path.stat().st_size
                if size>25*1024*1024 :  #  apx 25MB
                    self.print_color("❌ File too large (25MB max)",Fore.RED) # emoji taken from online.....
                    continue
                    
                attachments.append(path)
                size_mb=size/1024/1024
                self.print_color(f"✓ Added : {path.name} ({size_mb:.1f}MB)",Fore.GREEN)
            else:
                self.print_color("❌ File not found",Fore.RED) # emoji taken from online.....
                
        return attachments
        
    def create_message(self,sender_email,recipient,subject,body,attachments,index) :
        """create email message"""
        msg=EmailMessage()
        
        # replace placeholders
        subject=subject.replace('{num}',str(index))
        subject=subject.replace('{name}',recipient.split('@')[0])
        
        body=body.replace('{num}',str(index))
        body=body.replace('{name}',recipient.split('@')[0])
        body=body.replace('{email}',recipient)
        
        msg['Subject']=subject
        msg['From']=sender_email
        msg['To']=recipient
        msg.set_content(body)
        
        # add attachments
        for attachment in attachments :
            try :
                with open(attachment,'rb') as f :
                    file_data=f.read()
                    ctype,encoding=mimetypes.guess_type(attachment)
                    if ctype is None :
                        ctype='application/octet-stream'
                    maintype,subtype=ctype.split('/',1)
                    
                    msg.add_attachment(
                        file_data,
                        maintype=maintype,
                        subtype=subtype,
                        filename=attachment.name
                    )
            except Exception as e :
                self.print_color(f"⚠️ Attachment error : {e}",Fore.YELLOW) # emoji taken from online.....
                
        return msg
        
    def send_emails(self,emails,subject,body,sender_email,password,attachments) :
        """send all emails"""
        self.print_color(f"\n SENDING...... {len(emails)} EMAILS",Fore.CYAN)
        
        # connect to Gmail SMTP
        try :
            # create secure connection
            context=ssl.create_default_context()
            server=smtplib.SMTP('smtp.gmail.com',587)
            server.ehlo()
            server.starttls(context=context)
            server.ehlo()
            
            # login with app password
            server.login(sender_email,password)
            self.print_color("✓ Connected to Gmail",Fore.GREEN) # emoji taken form online .....
            
        except smtplib.SMTPAuthenticationError:
            self.print_color("❌ Authentication failed !", Fore.RED)# emoji taken form online .....
            self.print_color("Make sure you're using an App Password , not your regular password",Fore.YELLOW)
            self.show_gmail_setup()
            return
        except Exception as e :
            self.print_color(f"❌ Connection failed : {e}",Fore.RED)# emoji taken form online .....
            return
            
        # send emails
        for a,email in enumerate(emails,1) :
            try :
                msg=self.create_message(sender_email,email,subject,body,attachments,a)
                server.send_message(msg)
                
                self.sent+=1
                self.print_color(f"✓ Sent {a}/{len(emails)} : {email}", Fore.GREEN)# emoji taken form online .....
                
                # small delay to avoid spam detection
                if a<len(emails) :
                    time.sleep(random.uniform(1,3))
                    
            except Exception as e :
                self.failed+=1
                self.print_color(f"❌ Failed {a}/{len(emails)} : {email} - {e}",Fore.RED)# emoji taken form online .....
                
        server.quit()
        self.show_results()
        
    def show_results(self) :
        """show final results"""
        total=self.sent + self.failed
        self.print_color(f"\n📊 RESULTS",Fore.CYAN)# emoji taken form online .....
        self.print_color(f"Total : {total}",Fore.WHITE)
        self.print_color(f"Sent : {self.sent}",Fore.GREEN)
        self.print_color(f"Failed : {self.failed}",Fore.RED)
        
        if total > 0 :
            success_rate=(self.sent/total)*100
            self.print_color(f"Success Rate : {success_rate:.1f}%",Fore.YELLOW)
            
    def run(self) :
        """main application"""
        try :
            self.print_header()
            
            # get all inputs
            emails=self.get_emails()
            subject,body=self.get_message()
            attachments=self.add_attachments()
            sender_email,password=self.get_credentials()
            
            # show summary
            self.print_color(f"\n📋 SUMMARY",Fore.YELLOW)# emoji taken form online .....
            self.print_color(f"Recipients : {len(emails)}",Fore.WHITE)
            self.print_color(f"Subject : {subject}",Fore.WHITE)
            self.print_color(f"Attachments : {len(attachments)}",Fore.WHITE)
            
            # confirm
            confirm=input(f"\n{Fore.YELLOW}Send emails? (y/n) : {Style.RESET_ALL}").lower()
            if confirm!='y' :
                self.print_color("❌ Cancelled",Fore.YELLOW)# emoji taken form online .....
                return
                
            # send
            self.send_emails(emails,subject,body,sender_email,password,attachments)
            
        except KeyboardInterrupt:
            self.print_color("\n⚠ Interrupted", Fore.YELLOW) # emoji taken form online .....
        except Exception as e :
            self.print_color(f"❌ Error: {e}", Fore.RED)# emoji taken form online .....

def main() :
    sender=EmailSender()
    sender.run()

main()
# end of code