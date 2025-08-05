revision = "0000000006"
down_revision = "0000000005"


def upgrade(migration):
    migration.create_table(
        "task",
        """
            "entity_id" varchar(32) NOT NULL,
            "version" varchar(32) NOT NULL,
            "previous_version" varchar(32) DEFAULT '00000000000000000000000000000000',
            "active" boolean DEFAULT true,
            "changed_by_id" varchar(32) DEFAULT NULL,
            "changed_on" timestamp NULL DEFAULT CURRENT_TIMESTAMP,
            "name" varchar(128) NOT NULL,
            "is_completed" boolean DEFAULT false,
            "person_id" varchar(32) NOT NULL,
            PRIMARY KEY ("entity_id"),
            FOREIGN KEY ("person_id") REFERENCES "person"("entity_id") ON DELETE CASCADE
        """
    )

    migration.add_index("task", "task_person_id_ind", "person_id")
    migration.add_index("task", "task_is_completed_ind", "is_completed")

    migration.create_table(
        "task_audit",
        """
            "entity_id" varchar(32) NOT NULL,
            "version" varchar(32) NOT NULL,
            "previous_version" varchar(32) DEFAULT '00000000000000000000000000000000',
            "active" boolean DEFAULT true,
            "changed_by_id" varchar(32) DEFAULT NULL,
            "changed_on" timestamp NULL DEFAULT CURRENT_TIMESTAMP,
            "name" varchar(128) NOT NULL,
            "is_completed" boolean DEFAULT false,
            "person_id" varchar(32) NOT NULL
        """
    )

    migration.update_version_table(version=revision)


def downgrade(migration):
    migration.drop_table("task")
    migration.drop_table("task_audit")
    migration.update_version_table(version=down_revision)