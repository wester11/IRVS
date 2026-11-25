# Заметки в kubernetes

Манифесты для сайта из lab1-docker: postgres в StatefulSet (данные на PVC) и сайт в Deployment.
Все лежит в namespace `slavkin`.

Образ сайта собирает github actions (см. `.github/workflows/build.yml`) и кладет в `ghcr.io/wester11/irvs-notes:1.1`.

Образ postgres в `db.yaml` взят с зеркала `mirror.gcr.io`: с docker hub нода кластера не смогла скачать (таймаут).

## Перед запуском

Посмотреть, какие в кластере есть storage class (`kubectl get sc`). В `db.yaml` стоит `local-path`,
если там другой - поменять.

## Запуск

Конфиг кластера в репозитории не лежит, путь к нему задается так (PowerShell):

```
$env:KUBECONFIG = "C:\путь\до\config.yaml"
```

Дальше:

```
kubectl create namespace slavkin
kubectl -n slavkin create secret generic db-secret --from-literal=DB_PASSWORD=ПАРОЛЬ
kubectl apply -k .
kubectl -n slavkin get pods
```

Пароль в манифестах не хранится, секрет создается руками.

Открыть сайт без ingress:

```
kubectl -n slavkin port-forward svc/web 8080:80
```

и http://localhost:8080

## Проверить, что данные не пропадают

Добавить пару заметок на сайте, потом убить под с базой:

```
kubectl -n slavkin delete pod db-0
```

Он пересоздастся и подцепит тот же PVC, заметки останутся.

Сайт можно размножить: `kubectl -n slavkin scale deployment web --replicas=2`

## Удалить все

```
kubectl delete -k .
kubectl -n slavkin delete pvc data-db-0
```

PVC от StatefulSet сам не удаляется, поэтому отдельной командой.
