import threading
import os
from main import app, run_bot

if __name__ == "__main__":
    # Start bot in background thread
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.daemon = True
    bot_thread.start()

    # Run Flask app (platform provides PORT)
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
