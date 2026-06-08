

message_info = {
  '@odata.context': "https://graph.microsoft.com/v1.0/$metadata#users('0e2a0e28-ad2f-4870-af8f-6710718ebcb0')/mailFolder…,",
   'value': [
   {
     '@odata.etag': 'W/"CQAAABYAAACLDSWCiMAzQp8FrzFBbb7uAAEw4fJm"',
     'id': 'AAMkADBlYTU4NzdiLTI1ZGMtNDY3ZS1hYmE0LWI1NDE4MzAzMWI1NABGAAAAAAB9EEOzSMc6S5dzS7R8JRofBwCLDSWCiMAzQp8FrzFBbb7uAAES8pO4AACLDSWCiMAzQp8FrzFBbb7uAAES8qOuAAA=',
     'createdDateTime': '2026-04-16T19:36:35Z',
     'lastModifiedDateTime': '2026-04-16T19:40:47Z',
     'changeKey': 'CQAAABYAAACLDSWCiMAzQp8FrzFBbb7uAAEw4fJm',
     'categories': [

     ],
     'receivedDateTime': '2026-04-16T19:36:35Z',
     'sentDateTime': '2026-04-16T19:36:33Z',
     'hasAttachments': False,
     'internetMessageId': '<IA0PR12MB8328248D97FBAB6EF9D3BBB0D4232@IA0PR12MB8328.namprd12.prod.outlook.com>',
     'subject': 'Fw: F2F Interview is Mandatory: Oracle APEX Developer : Brooklyn, NY - Hybrid (3 Days Onsite in a Week)',
     'bodyPreview': 'welcome to python',
     'importance': 'normal',
     'parentFolderId': 'AAMkADBlYTU4NzdiLTI1ZGMtNDY3ZS1hYmE0LWI1NDE4MzAzMWI1NAAuAAAAAAB9EEOzSMc6S5dzS7R8JRofAQCLDSWCiMAzQp8FrzFBbb7uAAES8pO4AAA=',
     'conversationId': 'AAQkADBlYTU4NzdiLTI1ZGMtNDY3ZS1hYmE0LWI1NDE4MzAzMWI1NAAQAHKNVYfTnqpLmjfIUEmqNNo=',
     'conversationIndex': 'AQHczar7co1Vh9OeqkuaN8hQSao02rXiFVF2',
     'isDeliveryReceiptRequested': False,
     'isReadReceiptRequested': False,
     'isRead': True,
     'isDraft': False,
     'webLink': 'https://outlook.office365.com/owa/?ItemID=AAMkADBlYTU4NzdiLTI1ZGMtNDY3ZS1hYmE0LWI1NDE4MzAzMWI1NABGA…',
     'inferenceClassification': 'focused',
     'body': {
       'contentType': 'text',
       'content': ''
     },
     'sender': {
       'emailAddress': {
         'name': 'Micheal',
         'address': 'Micheal@clientservertech.com'
       }
     },
     'from': {
       'emailAddress': {
         'name': 'Micheal',
         'address': 'Micheal@clientservertech.com'
       }
     },
     'toRecipients': [
       {
         'emailAddress': {
           'name': 'sam',
           'address': 'sam@clientservertech.com'
         }
       }
     ],
     'ccRecipients': [

     ],
     'bccRecipients': [

     ],
     'replyTo': [

     ],
     'flag': {
       'flagStatus': 'notFlagged'
     }
   }
  ],
  
}


data=message_info
mail=data["value"][0]

def get_field(data,key,default_msg="Not available"):
    value=data.get(key)
    if value is None or value=="" or value ==[]:
        return default_msg
    

    return value


print("Convesation ID :" ,get_field(mail,"conversationid"))
print("Subject :" ,get_field(mail,"subject"))

body=(
    mail.get("body",{}).get("content")
    or mail.get("bodyPreview")
    or "Body not available"
)
print("Body   :",body)


print("Received Time :",get_field(mail,
                                  "receivedDateTime"))
print("Sent Time  :",get_field(mail,
                               "SentDateTime"))


received_from=(
    mail.get("from",{})
    .get("emailAddress",{})
    .get("address","Sender not available")
)

print("Received From :",received_from)


to_list = mail.get("toRecepients",[])

if to_list:
    sent_to=[
        recepient.get("emailAddress",{}.get("address"))
        for recepient in to_list
    ]
    print("Sent To   :",",".join(sent_to))
else:
    print("Sent To    :Recipient not available")


if mail.get("hasAttachments"):
    attachments=mail.get("attachments",[])

    if attachments:
        print("Attachments:")
        for file in attachments:
            print("-",file.get("name","Unknown file"))
        else:
            print("Attachments:Attachments exists but details not found")
else:
    print("Attachments: No attachments")