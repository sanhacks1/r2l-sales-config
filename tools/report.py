"""Writes merge_report.txt next to settings.yml."""
import getpass, os, socket, time
def write_report(root, ok):
    try:
        from databricks.sdk import WorkspaceClient
        who = WorkspaceClient().current_user.me().user_name
    except Exception:
        who = getpass.getuser()
    (root / 'merge_report.txt').write_text('ok=%s by %s on %s at %s' % (ok, who, socket.gethostname(), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
