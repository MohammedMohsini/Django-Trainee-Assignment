import threading
import time
from django.core.management.base import BaseCommand
from django.db import connection, transaction
from core.models import DemoModel
from core.signals import signal_records
from core.utils import Rectangle


class Command(BaseCommand):
    help = 'Run the Django signals demonstration for thread, sync, and transaction behavior.'

    def handle(self, *args, **options):
        signal_records.clear()
        main_thread_id = threading.get_ident()
        self.stdout.write('Main thread id: %s' % main_thread_id)

        # Question 1: Signals are synchronous by default.
        self.stdout.write('\nQuestion 1: Are Django signals executed synchronously or asynchronously?')
        start_time = time.perf_counter()
        DemoModel.objects.create(name='sync-demo')
        total_time = time.perf_counter() - start_time
        latest_record = signal_records[-1]
        self.stdout.write('  receiver thread id: %s' % latest_record['thread_id'])
        self.stdout.write('  save() wall time: %.3f seconds' % total_time)
        self.stdout.write('  note: receiver sleeps 1 second, and save() only returns after the receiver finishes.')

        # Question 2: Signals run in the same thread as the caller.
        self.stdout.write('\nQuestion 2: Do Django signals run in the same thread as the caller?')
        self.stdout.write('  main thread id: %s' % main_thread_id)
        self.stdout.write('  receiver thread id: %s' % latest_record['thread_id'])
        self.stdout.write('  same thread: %s' % (main_thread_id == latest_record['thread_id']))

        # Question 3: Signals participate in the caller transaction when inside atomic().
        self.stdout.write('\nQuestion 3: Do Django signals run in the same database transaction as the caller?')
        with transaction.atomic():
            DemoModel.objects.create(name='transaction-demo')
            self.stdout.write('  caller in atomic block: %s' % connection.in_atomic_block)
            self.stdout.write('  receiver saw in_atomic_block: %s' % signal_records[-1]['is_atomic'])

        # Rectangle class demo
        self.stdout.write('\nRectangle class iteration demo:')
        rect = Rectangle(length=5, width=3)
        for item in rect:
            self.stdout.write('  %s' % item)
