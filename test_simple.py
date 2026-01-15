import unittest
import logging
from pymilvus import connections, db


# 配置全局 logger
def setup_logger():
    logger = logging.getLogger('test_logger')
    logger.setLevel(logging.DEBUG)

    # 避免重复添加 handler
    if not logger.handlers:
        ch = logging.StreamHandler()
        ch.setLevel(logging.DEBUG)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        ch.setFormatter(formatter)
        logger.addHandler(ch)

    return logger

# Milvus Configs
MILVUS_HOST = 'localhost'
MILVUS_PORT = 19530
MILVUS_DB_NAME = 'demo'
MILVUS_USERNAME = ''
MILVUS_PASSWORD = ''


class TestSimple(unittest.TestCase):

    def setUp(self):
        self.logger = setup_logger()
        self.logger.info("Setting up test...")
        super().setUp()

    def tearDown(self):
        self.logger.info("Tearing down test...")
        super().tearDown()

    def _connect(self):
        connections.connect(
            user=MILVUS_USERNAME,
            password=MILVUS_PASSWORD,
            host=MILVUS_HOST,
            port=MILVUS_PORT
        )

        db_list = db.list_database()
        self.logger.info(f"milvus: db list: {db_list}")

        if MILVUS_DB_NAME not in db_list:
            db.create_database(MILVUS_DB_NAME)

        db.using_database(MILVUS_DB_NAME)

        connections.connect(
            user=MILVUS_USERNAME,
            password=MILVUS_PASSWORD,
            host=MILVUS_HOST,
            port=MILVUS_PORT,
            db_name=MILVUS_DB_NAME
        )

    def test_connect(self):
        self._connect()


if __name__ == '__main__':
    unittest.main()
