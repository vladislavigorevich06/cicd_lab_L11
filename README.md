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

<img width="1919" height="860" alt="Снимок экрана 2026-12-10 181630" src="https://github.com/user-attachments/assets/9fa1c683-e745-44c5-98c2-4068c7d122f3" />


## 2. Настройка работы с ветками Git

В репозитории используются три ветки:

| Ветка | Назначение |
|---|---|
| dev | Разработка и тестирование |
| main | Проверенный исходный код |
| release | Манифесты для автоматического развёртывания |

Для основной ветки main создано правило защиты `main-protect`.

<img width="1919" height="997" alt="Снимок экрана 2026-12-10 183027" src="https://github.com/user-attachments/assets/851bf364-0a40-4e09-b6bf-7200d5bc0f65" />


Перенос изменений осуществляется через Pull Request после успешного прохождения проверок CI.

<img width="1919" height="868" alt="Снимок экрана 2026-12-10 183310" src="https://github.com/user-attachments/assets/cd9d9b45-1734-4581-8dd4-15a826d095c2" />


## 3. Continuous Delivery

В файле `.github/workflows/release.yml` настроен автоматический процесс публикации приложения.

После слияния изменений в main выполняются следующие задания:

- `push_to_registry` — сборка и публикация Docker-образа.
- `touch-k8s-manifest` — обновление Kubernetes-манифеста в ветке release.

<img width="1919" height="853" alt="Снимок экрана 2026-12-10 184803" src="https://github.com/user-attachments/assets/7da8a645-3bba-41fd-9390-d407c8155a4f" />


Общий результат выполнения пайплайнов GitHub Actions:

<img width="1915" height="622" alt="Снимок экрана 2026-12-10 184930" src="https://github.com/user-attachments/assets/611c82e1-a353-4e90-be3e-b3b668cff080" />


Docker-образы публикуются в репозитории `vladislavigorevich/devops-psu` с тегом latest и уникальным идентификатором коммита.

<img width="1915" height="1064" alt="Снимок экрана 2026-12-10 185207" src="https://github.com/user-attachments/assets/93af56bb-a0e2-4c78-9ed0-e506b81e7b56" />


## 4. Continuous Deployment

В локальном кластере Kubernetes установлен ArgoCD.

Проверка состояния компонентов:

```bash
kubectl get pods -n argocd
```

<img width="1025" height="408" alt="Снимок экрана 2026-12-10 185903" src="https://github.com/user-attachments/assets/816f1d5a-9ec3-4a34-b03a-4034429327dc" />


Создано приложение devops-psu, отслеживающее Kubernetes-манифесты из ветки release. Включена автоматическая синхронизация состояния кластера с GitHub.

Первоначальное развёртывание успешно завершено. Приложение получило статусы Healthy и Synced.

<img width="1035" height="972" alt="Снимок экрана 2026-12-10 192301" src="https://github.com/user-attachments/assets/be4f04a2-8b91-49f7-b5e5-18820164c631" />


## 5. Проверка полного CI/CD цикла

Для доступа к приложению используется проброс порта:

```bash
kubectl port-forward -n devops-psu svc/service-devops 12345:12345
```

Первая версия приложения доступна по адресу http://localhost:12345.

<img width="1085" height="609" alt="Снимок экрана 2026-12-10 192447" src="https://github.com/user-attachments/assets/5be81e30-4b30-4e64-8809-98f0a2131630" />


Для проверки обновления изменён файл index.html в ветке dev. После прохождения проверок CI изменения перенесены в main через Pull Request.

<img width="1919" height="993" alt="Снимок экрана 2026-12-10 192758" src="https://github.com/user-attachments/assets/913cee67-c31e-48c7-b1d8-a667082bad1a" />


В результате работы CI/CD-процесса опубликован новый образ, обновлены манифесты и развёрнута вторая версия приложения в Kubernetes.

<img width="1081" height="968" alt="Снимок экрана 2026-12-10 194948" src="https://github.com/user-attachments/assets/0420d481-cd0b-4faa-be85-0c0f75f85e09" />


При обновлении возникали временные проблемы с внутренним DNS Kubernetes, однако развёртывание новой версии приложения состоялось.

## Вывод

В ходе лабораторной работы реализован CI/CD-процесс с использованием GitHub Actions, Docker Hub и ArgoCD.

Успешно выполнены автоматические проверки исходного кода, юнит-тестирование, сборка и публикация Docker-образов, синхронизация Kubernetes-манифестов и обновление приложения с версии v1 до v2.

## Ссылки

- [GitHub Actions](https://github.com/vladislavigorevich06/cicd_lab_L11/actions)
- [Docker Hub](https://hub.docker.com/r/vladislavigorevich06/devops-psu)
