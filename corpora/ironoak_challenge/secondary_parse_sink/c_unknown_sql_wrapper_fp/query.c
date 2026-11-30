#include <stdio.h>
#include <stdlib.h>

extern int send_query_packet(const char *sql);

int lookup_record_id(const char *raw_id) {
    char *end = NULL;
    long id = strtol(raw_id, &end, 10);
    if (end == raw_id || *end != '\0') return -1;
    char buf[128];
    snprintf(buf, sizeof(buf), "SELECT value FROM kv WHERE id = %ld", id);
    return send_query_packet(buf);
}
