import threading
import time
from django.db import connection
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import DemoModel

signal_records = []

@receiver(post_save, sender=DemoModel)
def demo_model_post_save(sender, instance, created, **kwargs):
    record = {
        'sender': sender.__name__,
        'instance_pk': instance.pk,
        'created': created,
        'thread_id': threading.get_ident(),
        'is_atomic': connection.in_atomic_block,
        'timestamp': time.perf_counter(),
    }
    signal_records.append(record)
    # Sleep inside the receiver to prove Django waits for the receiver before returning.
    time.sleep(1)
