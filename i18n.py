class i18n_info:
    version = "2026062901"
    fit = {
        "version":"1.0.00",
        "compatibility":"previously"
    }
    #previously :Can be used before the current version, backward compatible
    #present :Applies only to the current version and is not backward compatible
    
class zh_cn:
    class server:
        class start:
            dircheck = "检查文件夹可用性..."
            dircreate = "创建文件夹"
            class loadconfig:
                info = "加载主配置文件..."
                fail = "无法加载主配置文件"
            scanplugin = "扫描插件文件夹"
            class loading:
                info = "装载"
                class registeroverridewarn:
                    class text:
                        front = "插件"
                        behind = "的以下指令与现有注册表冲突，已取消覆盖"
                class invalidregisterwarn:
                    class text:
                        front = "插件"
                        behind = "不是标准的PSAS插件，它不含有效的注册表"
                class apiversionwarn:
                    class text:
                        front = "插件"
                        behind = "可能无法正常工作，它的api版本与PSAS不匹配"
                class loadfail:
                    class text:
                        front = "装载"
                        behind = "失败"
            class indexpage:
                info = "加载主页文件..."
                fail = "无法加载主页文件"
        class confignote:
            class server:
                port = "服务器端口"
                threads = "多线程并发数量"
                connectionlimit = "连接数限制"
                senddebuginfo = "是否在出现错误时返回调试信息"
            class plugins:
                url = "插件功能的URL调用地址的父路径"
                checkapiversion = "启用API版本检查"
                avoidfunctionoverride = "避免功能覆盖，且在发生冲突时打印信息"
            class statics:
                class enabled:
                    t1 = "启用'statics/'静态文件获取接口(PSAS方案)"
                    t2 = "关闭后可通过Flask方案来实现"
                whitelist = "启用白名单过滤静态文件获取请求(仅限PSAS方案)"
            class debugger:
                class enabled:
                    t1 = "启用'debugger/'功能接口"
                    t2 = "不建议在生产环境启用这个功能"
        class infopanel:
            port = "端口"
            threads = "线程"
            connectionlimit = "连接数限制"
            loadtime = "加载基本组件用时"
            mountcount = "已装载的插件"
            apiversion = "API版本"
            register = "注册表"
    class client:
        class errors:
            class statics:
                disabled = "静态文件未被允许"
                notfound = "无效的静态文件"
                internal = "静态文件无法被读取"
            class mainfunction:
                class voidregistry:
                    class text:
                        front = "注册表包含的指令"
                        behind = "似乎未指向任何包名"
                class failure:
                    class allowoutput:
                        class text:
                            front = "调用插件指令"
                            behind = "时失败"
                    class notallowoutput:
                        text = "无法调用插件指令"
                    class invalidurl:
                        text = "不存在的插件/接口"
            class debugapi:
                class disabled:
                    text = "本服务器未启用调试接口"
                    
                    
class zh_tw(zh_cn):
    class server:
        class start:
            dircheck = "檢查資料夾可用性..."
            dircreate = "建立資料夾"
            class loadconfig:
                info = "載入主設定檔..."
                fail = "無法載入主設定檔"
            scanplugin = "掃描外掛資料夾"
            class loading:
                info = "載入中"
                class registeroverridewarn:
                    class text:
                        front = "外掛"
                        behind = "的以下指令與現有登錄表衝突，已取消覆蓋"
                class invalidregisterwarn:
                    class text:
                        front = "外掛"
                        behind = "不是標準的 PSAS 外掛，它不含有效的登錄表"
                class apiversionwarn:
                    class text:
                        front = "外掛"
                        behind = "可能無法正常運作，它的 API 版本與 PSAS 不相符"
                class loadfail:
                    class text:
                        front = "載入"
                        behind = "失敗"
            class indexpage:
                info = "載入首頁檔案..."
                fail = "無法載入首頁檔案"
        class confignote:
            class server:
                port = "伺服器連接埠"
                threads = "多執行緒並行數量"
                connectionlimit = "連線數限制"
                senddebuginfo = "是否在發生錯誤時回傳除錯資訊"
            class plugins:
                url = "外掛功能的 URL 呼叫位址的父路徑"
                checkapiversion = "啟用 API 版本檢查"
                avoidfunctionoverride = "避免功能覆蓋，且在發生衝突時印出資訊"
            class statics:
                class enabled:
                    t1 = "啟用 'statics/' 靜態檔案取得介面 (PSAS 方案)"
                    t2 = "關閉後可透過 Flask 方案來實現"
                whitelist = "啟用白名單過濾靜態檔案取得請求 (僅限 PSAS 方案)"
            class debugger:
                class enabled:
                    t1 = "啟用 'debugger/' 功能介面"
                    t2 = "不建議在正式環境啟用此功能"
        class infopanel:
            port = "連接埠"
            threads = "執行緒"
            connectionlimit = "連線數限制"
            loadtime = "載入基本元件用時"
            mountcount = "已裝載的外掛"
            apiversion = "API 版本"
            register = "登錄表"
    class client:
        class errors:
            class statics:
                disabled = "靜態檔案未被允許"
                notfound = "無效的靜態檔案"
                internal = "靜態檔案無法被讀取"
            class mainfunction:
                class voidregistry:
                    class text:
                        front = "登錄表包含的指令"
                        behind = "似乎未指向任何套件名稱"
                class failure:
                    class allowoutput:
                        class text:
                            front = "呼叫外掛指令"
                            behind = "時失敗"
                    class notallowoutput:
                        text = "無法呼叫外掛指令"
                    class invalidurl:
                        text = "不存在的外掛／介面"
            class debugapi:
                class disabled:
                    text = "本伺服器未啟用除錯介面"
                    

class zh_hk(zh_cn):
    class server:
        class start:
            dircheck = "檢查資料夾可用性..."
            dircreate = "建立資料夾"
            class loadconfig:
                info = "載入主設定檔..."
                fail = "無法載入主設定檔"
            scanplugin = "掃描插件資料夾"
            class loading:
                info = "載入中"
                class registeroverridewarn:
                    class text:
                        front = "插件"
                        behind = "的以下指令與現有註冊表衝突，已取消覆蓋"
                class invalidregisterwarn:
                    class text:
                        front = "插件"
                        behind = "不是標準的 PSAS 插件，它不含有效的註冊表"
                class apiversionwarn:
                    class text:
                        front = "插件"
                        behind = "可能無法正常運作，它的 API 版本與 PSAS 不相符"
                class loadfail:
                    class text:
                        front = "載入"
                        behind = "失敗"
            class indexpage:
                info = "載入首頁檔案..."
                fail = "無法載入首頁檔案"
        class confignote:
            class server:
                port = "伺服器端口"
                threads = "多線程並行數量"
                connectionlimit = "連線數限制"
                senddebuginfo = "是否在發生錯誤時回傳調試資訊"
            class plugins:
                url = "插件功能的 URL 呼叫位址的父路徑"
                checkapiversion = "啟用 API 版本檢查"
                avoidfunctionoverride = "避免功能覆蓋，且在發生衝突時輸出資訊"
            class statics:
                class enabled:
                    t1 = "啟用 'statics/' 靜態檔案獲取接口 (PSAS 方案)"
                    t2 = "關閉後可透過 Flask 方案來實現"
                whitelist = "啟用白名單過濾靜態檔案獲取請求 (僅限 PSAS 方案)"
            class debugger:
                class enabled:
                    t1 = "啟用 'debugger/' 功能接口"
                    t2 = "不建議在生產環境啟用此功能"
        class infopanel:
            port = "端口"
            threads = "線程"
            connectionlimit = "連線數限制"
            loadtime = "載入基本組件用時"
            mountcount = "已裝載的插件"
            apiversion = "API 版本"
            register = "註冊表"
    class client:
        class errors:
            class statics:
                disabled = "靜態檔案未被允許"
                notfound = "無效的靜態檔案"
                internal = "靜態檔案無法被讀取"
            class mainfunction:
                class voidregistry:
                    class text:
                        front = "註冊表包含的指令"
                        behind = "似乎未指向任何套件名稱"
                class failure:
                    class allowoutput:
                        class text:
                            front = "調用插件指令"
                            behind = "時失敗"
                    class notallowoutput:
                        text = "無法調用插件指令"
                    class invalidurl:
                        text = "不存在的插件／接口"
            class debugapi:
                class disabled:
                    text = "本伺服器未啟用調試接口"
                    

class en_us(zh_cn):
    class server:
        class start:
            dircheck = "Checking folder availability..."
            dircreate = "Creating folder"
            class loadconfig:
                info = "Loading main configuration file..."
                fail = "Unable to load main configuration file"
            scanplugin = "Scanning plugin folder"
            class loading:
                info = "Loading"
                class registeroverridewarn:
                    class text:
                        front = "Plugin"
                        behind = "has the following commands conflicting with existing registry, override canceled"
                class invalidregisterwarn:
                    class text:
                        front = "Plugin"
                        behind = "is not a standard PSAS plugin; it does not contain a valid registry"
                class apiversionwarn:
                    class text:
                        front = "Plugin"
                        behind = "may not work properly; its API version does not match PSAS"
                class loadfail:
                    class text:
                        front = "Loading"
                        behind = "failed"
            class indexpage:
                info = "Loading homepage file..."
                fail = "Unable to load homepage file"
        class confignote:
            class server:
                port = "Server port"
                threads = "Number of concurrent threads"
                connectionlimit = "Connection limit"
                senddebuginfo = "Whether to return debug information when an error occurs"
            class plugins:
                url = "Parent path for plugin function URL calls"
                checkapiversion = "Enable API version checking"
                avoidfunctionoverride = "Avoid function override and print information when conflicts occur"
            class statics:
                class enabled:
                    t1 = "Enable 'statics/' static file serving interface (PSAS scheme)"
                    t2 = "When disabled, can be replaced with Flask scheme"
                whitelist = "Enable whitelist filtering for static file requests (PSAS scheme only)"
            class debugger:
                class enabled:
                    t1 = "Enable 'debugger/' functional interface"
                    t2 = "Not recommended to enable this feature in production environment"
        class infopanel:
            port = "Port"
            threads = "Threads"
            connectionlimit = "Connection limit"
            loadtime = "Time to load basic components"
            mountcount = "Plugins mounted"
            apiversion = "API version"
            register = "Registry"
    class client:
        class errors:
            class statics:
                disabled = "Static files are not allowed"
                notfound = "Invalid static file"
                internal = "Static file cannot be read"
            class mainfunction:
                class voidregistry:
                    class text:
                        front = "Commands contained in the registry"
                        behind = "do not seem to point to any package name"
                class failure:
                    class allowoutput:
                        class text:
                            front = "Calling plugin command"
                            behind = "failed"
                    class notallowoutput:
                        text = "Unable to call plugin command"
                    class invalidurl:
                        text = "Non-existent plugin/interface"
            class debugapi:
                class disabled:
                    text = "Debug interface is not enabled on this server"
                    

class fr_fr(zh_cn):
    class server:
        class start:
            dircheck = "Vérification de la disponibilité du dossier..."
            dircreate = "Création du dossier"
            class loadconfig:
                info = "Chargement du fichier de configuration principal..."
                fail = "Impossible de charger le fichier de configuration principal"
            scanplugin = "Scan du dossier des plugins"
            class loading:
                info = "Chargement"
                class registeroverridewarn:
                    class text:
                        front = "Le plugin"
                        behind = "a les commandes suivantes en conflit avec le registre existant, l'écrasement a été annulé"
                class invalidregisterwarn:
                    class text:
                        front = "Le plugin"
                        behind = "n'est pas un plugin PSAS standard, il ne contient pas de registre valide"
                class apiversionwarn:
                    class text:
                        front = "Le plugin"
                        behind = "peut ne pas fonctionner correctement, sa version d'API ne correspond pas à PSAS"
                class loadfail:
                    class text:
                        front = "Chargement"
                        behind = "échoué"
            class indexpage:
                info = "Chargement du fichier de la page d'accueil..."
                fail = "Impossible de charger le fichier de la page d'accueil"
        class confignote:
            class server:
                port = "Port du serveur"
                threads = "Nombre de threads simultanés"
                connectionlimit = "Limite de connexions"
                senddebuginfo = "Retourner ou non des informations de débogage en cas d'erreur"
            class plugins:
                url = "Chemin parent de l'URL d'appel des fonctions du plugin"
                checkapiversion = "Activer la vérification de version d'API"
                avoidfunctionoverride = "Éviter l'écrasement de fonctions et afficher les informations en cas de conflit"
            class statics:
                class enabled:
                    t1 = "Activer l'interface de récupération des fichiers statiques 'statics/' (solution PSAS)"
                    t2 = "Lorsqu'il est désactivé, peut être réalisé via la solution Flask"
                whitelist = "Activer le filtrage par liste blanche pour les requêtes de fichiers statiques (solution PSAS uniquement)"
            class debugger:
                class enabled:
                    t1 = "Activer l'interface fonctionnelle 'debugger/'"
                    t2 = "Il est déconseillé d'activer cette fonctionnalité en environnement de production"
        class infopanel:
            port = "Port"
            threads = "Threads"
            connectionlimit = "Limite de connexions"
            loadtime = "Temps de chargement des composants de base"
            mountcount = "Plugins montés"
            apiversion = "Version d'API"
            register = "Registre"
    class client:
        class errors:
            class statics:
                disabled = "Les fichiers statiques ne sont pas autorisés"
                notfound = "Fichier statique invalide"
                internal = "Le fichier statique ne peut pas être lu"
            class mainfunction:
                class voidregistry:
                    class text:
                        front = "Les commandes contenues dans le registre"
                        behind = "ne semblent pointer vers aucun nom de package"
                class failure:
                    class allowoutput:
                        class text:
                            front = "Appel de la commande du plugin"
                            behind = "échoué"
                    class notallowoutput:
                        text = "Impossible d'appeler la commande du plugin"
                    class invalidurl:
                        text = "Plugin/interface inexistant"
            class debugapi:
                class disabled:
                    text = "L'interface de débogage n'est pas activée sur ce serveur"
                    
                    
class ru_ru(zh_cn):
    class server:
        class start:
            dircheck = "Проверка доступности папки..."
            dircreate = "Создание папки"
            class loadconfig:
                info = "Загрузка основного конфигурационного файла..."
                fail = "Не удалось загрузить основной конфигурационный файл"
            scanplugin = "Сканирование папки плагинов"
            class loading:
                info = "Загрузка"
                class registeroverridewarn:
                    class text:
                        front = "Плагин"
                        behind = "имеет следующие команды, конфликтующие с существующим реестром, переопределение отменено"
                class invalidregisterwarn:
                    class text:
                        front = "Плагин"
                        behind = "не является стандартным плагином PSAS, так как не содержит действительного реестра"
                class apiversionwarn:
                    class text:
                        front = "Плагин"
                        behind = "может работать некорректно, его версия API не соответствует PSAS"
                class loadfail:
                    class text:
                        front = "Загрузка"
                        behind = "не удалась"
            class indexpage:
                info = "Загрузка файла главной страницы..."
                fail = "Не удалось загрузить файл главной страницы"
        class confignote:
            class server:
                port = "Порт сервера"
                threads = "Количество одновременно выполняемых потоков"
                connectionlimit = "Ограничение на количество соединений"
                senddebuginfo = "Возвращать ли отладочную информацию при возникновении ошибки"
            class plugins:
                url = "Базовый путь URL для вызова функций плагинов"
                checkapiversion = "Включить проверку версии API"
                avoidfunctionoverride = "Избегать переопределения функций и выводить информацию при конфликтах"
            class statics:
                class enabled:
                    t1 = "Включить интерфейс получения статических файлов 'statics/' (схема PSAS)"
                    t2 = "При отключении может быть реализовано через схему Flask"
                whitelist = "Включить фильтрацию по белому списку для запросов статических файлов (только для схемы PSAS)"
            class debugger:
                class enabled:
                    t1 = "Включить функциональный интерфейс 'debugger/'"
                    t2 = "Не рекомендуется включать эту функцию в производственной среде"
        class infopanel:
            port = "Порт"
            threads = "Потоки"
            connectionlimit = "Лимит соединений"
            loadtime = "Время загрузки базовых компонентов"
            mountcount = "Загруженные плагины"
            apiversion = "Версия API"
            register = "Реестр"
    class client:
        class errors:
            class statics:
                disabled = "Статические файлы запрещены"
                notfound = "Неверный статический файл"
                internal = "Не удалось прочитать статический файл"
            class mainfunction:
                class voidregistry:
                    class text:
                        front = "Команды, содержащиеся в реестре"
                        behind = "по-видимому, не указывают ни на одно имя пакета"
                class failure:
                    class allowoutput:
                        class text:
                            front = "Вызов команды плагина"
                            behind = "не удался"
                    class notallowoutput:
                        text = "Невозможно вызвать команду плагина"
                    class invalidurl:
                        text = "Несуществующий плагин/интерфейс"
            class debugapi:
                class disabled:
                    text = "Отладочный интерфейс не включён на этом сервере"
                    
                    
class es_es(zh_cn):
    class server:
        class start:
            dircheck = "Verificando disponibilidad de la carpeta..."
            dircreate = "Creando carpeta"
            class loadconfig:
                info = "Cargando archivo de configuración principal..."
                fail = "No se pudo cargar el archivo de configuración principal"
            scanplugin = "Escaneando carpeta de complementos"
            class loading:
                info = "Cargando"
                class registeroverridewarn:
                    class text:
                        front = "El complemento"
                        behind = "tiene los siguientes comandos en conflicto con el registro existente, se canceló la sobrescritura"
                class invalidregisterwarn:
                    class text:
                        front = "El complemento"
                        behind = "no es un complemento PSAS estándar, no contiene un registro válido"
                class apiversionwarn:
                    class text:
                        front = "El complemento"
                        behind = "puede no funcionar correctamente, su versión de API no coincide con PSAS"
                class loadfail:
                    class text:
                        front = "Carga"
                        behind = "fallida"
            class indexpage:
                info = "Cargando archivo de la página de inicio..."
                fail = "No se pudo cargar el archivo de la página de inicio"
        class confignote:
            class server:
                port = "Puerto del servidor"
                threads = "Número de hilos simultáneos"
                connectionlimit = "Límite de conexiones"
                senddebuginfo = "Si se debe devolver información de depuración cuando ocurre un error"
            class plugins:
                url = "Ruta padre de la URL de llamada a funciones del complemento"
                checkapiversion = "Activar verificación de versión de API"
                avoidfunctionoverride = "Evitar sobrescritura de funciones e imprimir información cuando ocurran conflictos"
            class statics:
                class enabled:
                    t1 = "Activar la interfaz de obtención de archivos estáticos 'statics/' (esquema PSAS)"
                    t2 = "Cuando está desactivado, se puede realizar mediante el esquema Flask"
                whitelist = "Activar filtrado por lista blanca para solicitudes de archivos estáticos (solo esquema PSAS)"
            class debugger:
                class enabled:
                    t1 = "Activar la interfaz funcional 'debugger/'"
                    t2 = "No se recomienda activar esta función en entornos de producción"
        class infopanel:
            port = "Puerto"
            threads = "Hilos"
            connectionlimit = "Límite de conexiones"
            loadtime = "Tiempo de carga de componentes básicos"
            mountcount = "Complementos montados"
            apiversion = "Versión de API"
            register = "Registro"
    class client:
        class errors:
            class statics:
                disabled = "Los archivos estáticos no están permitidos"
                notfound = "Archivo estático no válido"
                internal = "No se puede leer el archivo estático"
            class mainfunction:
                class voidregistry:
                    class text:
                        front = "Los comandos contenidos en el registro"
                        behind = "parecen no apuntar a ningún nombre de paquete"
                class failure:
                    class allowoutput:
                        class text:
                            front = "Llamada al comando del complemento"
                            behind = "falló"
                    class notallowoutput:
                        text = "No se puede llamar al comando del complemento"
                    class invalidurl:
                        text = "Complemento/interfaz inexistente"
            class debugapi:
                class disabled:
                    text = "La interfaz de depuración no está habilitada en este servidor"
