from kafka.admin import KafkaAdminClient, NewTopic

admin_client = KafkaAdminClient(bootstrap_servers="localhost:9092", client_id="hospital-admin")

topic_list = [
    NewTopic(name="patient.heartrate", num_partitions=3, replication_factor=1),
    NewTopic(name="patient.temperature", num_partitions=3, replication_factor=1),
    NewTopic(name="patient.oxygenlevel", num_partitions=3, replication_factor=1),
    NewTopic(name="patient.bloodpressure", num_partitions=3, replication_factor=1),
    NewTopic(name="patient.respiratoryrate", num_partitions=3, replication_factor=1),
    NewTopic(name="patient.alerts.critical", num_partitions=1, replication_factor=1),
    NewTopic(name="patient.alerts.warning", num_partitions=1, replication_factor=1),
]

admin_client.create_topics(new_topics=topic_list, validate_only=False)
print("Topics crees !")
