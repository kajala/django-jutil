from django.core.management import CommandParser
from jutil.email import make_email_recipient
from jutil.command import SafeCommand


class Command(SafeCommand):
    help = "Parses email recipient (debug)"

    def add_arguments(self, parser: CommandParser):
        parser.add_argument("recipient", type=str)

    def do(self, *args, **kwargs):  # pylint: disable=too-many-branches
        self.stdout.write(str(make_email_recipient(kwargs["recipient"])) + "\n")
