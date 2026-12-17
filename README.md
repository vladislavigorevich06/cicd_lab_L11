# Лабораторная работа №11 — CI/CD

## Цель работы

Изучить принципы непрерывной интеграции, доставки и развёртывания приложений. Настроить полноценный CI/CD-процесс с использованием GitHub Actions, Docker Hub, Kubernetes и ArgoCD.


## 1. Разработка приложения и настройка CI

Создано Python-приложение, представляющее собой HTTP-сервер, работающий на порту 8000. Разработаны юнит-тесты и Dockerfile для контейнеризации приложения.

В файле `.github/workflows/cicd.yml` настроены три этапа непрерывной интеграции:

- `lint` — проверка качества исходного кода с помощью Pylint.
- `unit-tests` — выполнение юнит-тестов с помощью Pytest.
- `build-test` — сборка Docker-образа, запуск контейнера и проверка HTTP-запросом.

Все три этапа успешно выполнены.
<img width="1892" height="496" alt="image" src="https://github.com/user-attachments/assets/f432c309-bb4a-43a5-ad0b-17c9f9d02123" />




## 2. Настройка работы с ветками Git

В репозитории используются три ветки:

| Ветка | Назначение |
|---|---|
| dev | Разработка и тестирование |
| main | Проверенный исходный код |
| release | Манифесты для автоматического развёртывания |

Для основной ветки main создано правило защиты `main-protect`.




Перенос изменений осуществляется через Pull Request после успешного прохождения проверок CI.




## 3. Continuous Delivery

В файле `.github/workflows/release.yml` настроен автоматический процесс публикации приложения.

После слияния изменений в main выполняются следующие задания:

- `push_to_registry` — сборка и публикация Docker-образа.
- `touch-k8s-manifest` — обновление Kubernetes-манифеста в ветке release.

<img width="1518" height="372" alt="image" src="https://github.com/user-attachments/assets/99cdcfd5-3b72-421e-87a9-288f98f943cb" />



Общий результат выполнения пайплайнов GitHub Actions:

<img width="1298" height="517" alt="image" src="https://github.com/user-attachments/assets/60d3d4c0-360b-4268-ab86-cd9ab7545a3a" />



Docker-образы публикуются в репозитории `vladislavigorevich/devops-psu` с тегом latest и уникальным идентификатором коммита.


<img width="951" height="571" alt="image" src="https://github.com/user-attachments/assets/9c84a672-6936-45a2-b75c-e3d5df744977" />


## 4. Continuous Deployment

В локальном кластере Kubernetes установлен ArgoCD.

Проверка состояния компонентов:

```bash
kubectl get pods -n argocd
```




Создано приложение devops-psu, отслеживающее Kubernetes-манифесты из ветки release. Включена автоматическая синхронизация состояния кластера с GitHub.

Первоначальное развёртывание успешно завершено. Приложение получило статусы Healthy и Synced.
<img width="1828" height="830" alt="image" src="https://github.com/user-attachments/assets/f6c92302-d409-48b0-9192-441257f8b911" />






## 5. Проверка полного CI/CD цикла

Для доступа к приложению используется проброс порта:

```bash
kubectl port-forward -n devops-psu svc/service-devops 12345:12345
```

Первая версия приложения доступна по адресу http://localhost:12345.
<img width="282" height="52" alt="image" src="https://github.com/user-attachments/assets/423fa7de-e437-4bf5-a080-4a1fa3445c61" />





Для проверки обновления изменён файл index.html в ветке dev. После прохождения проверок CI изменения перенесены в main через Pull Request.




В результате работы CI/CD-процесса опубликован новый образ, обновлены манифесты и развёрнута вторая версия приложения в Kubernetes.

<img width="573" height="117" alt="image" src="https://github.com/user-attachments/assets/35c88a89-d0ad-490a-b2e0-f9231a2c2f1d" />



При обновлении возникали временные проблемы с внутренним DNS Kubernetes, однако развёртывание новой версии приложения состоялось.

## Вывод

В ходе лабораторной работы реализован CI/CD-процесс с использованием GitHub Actions, Docker Hub и ArgoCD.

Успешно выполнены автоматические проверки исходного кода, юнит-тестирование, сборка и публикация Docker-образов, синхронизация Kubernetes-манифестов и обновление приложения с версии v1 до v2.

## Ссылки

- [GitHub Actions](https://github.com/vladislavigorevich06/cicd_lab_L11/actions)
- [Docker Hub](https://hub.docker.com/r/vladislavigorevich06/devops-psu)
