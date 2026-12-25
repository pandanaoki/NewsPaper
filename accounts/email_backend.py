from django.core.mail.backends.base import BaseEmailBackend


class ReadableConsoleBackend(BaseEmailBackend):

    def send_messages(self, email_messages):
        sent_count = 0

        for email_message in email_messages:
            recipients = email_message.recipients()

            if not recipients:
                continue

            print('\n' + '=' * 70)
            print(f'От: {email_message.from_email}')
            print(f'Кому: {", ".join(map(str, recipients))}')
            print(f'Тема: {email_message.subject}')
            print('-' * 70)

            print(email_message.body)

            print('=' * 70 + '\n')

            sent_count += 1

        return sent_count