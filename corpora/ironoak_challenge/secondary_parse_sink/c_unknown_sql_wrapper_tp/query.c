#include <stdio.h>

extern int send_query_packet(const char *sql);

int lookup_record(const char *user_key) {
    char buf[512];
    snprintf(buf, sizeof(buf), "SELECT value FROM kv WHERE k = '%s'", user_key);
    return send_query_packet(buf);
}
