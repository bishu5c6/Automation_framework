import logging
import os


class LogGen():
    @staticmethod
    def loggen():
        # 1. Get the base directory
        base_path = os.path.abspath(os.curdir)
        logs_dir = os.path.join(base_path, 'logs')

        # 2. CRITICAL: Create the directory if it doesn't exist
        if not os.path.exists(logs_dir):
            os.makedirs(logs_dir)

        path = os.path.join(logs_dir, 'automation.log')

        # 3. Use 'force=True' to ensure this config is applied
        logging.basicConfig(filename=path,
                            format='%(asctime)s: %(levelname)s: %(message)s',
                            datefmt='%m/%d/%Y %I:%M:%S %p',
                            force=True)  # Overwrites any previous logging configs

        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger