# Примусове завершення логування

import logging

# Налаштовуємо логер та обробники
logger = logging.getLogger(__name__)
file_handler = logging.FileHandler('app.log')
logger.addHandler(file_handler)

# Використовуємо логер
logger.info('Це інформаційне повідомлення')

# Завершуємо логування та видаляємо ресурси
logging.shutdown()