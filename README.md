
## 1. Recreate the BuildConfig + ImageStream

1. **+Add** → **Import from Git**
2. Repo URL: `https://github.com/ganeshgganesh744-cmyk/python1`
3. Confirm **Docker** build strategy is detected
4. Name it the same as before: `python-cron-test`
5. If the form offers **Resource type: CronJob**, pick that directly this time — skip the extra Deployment entirely (go to step 3 below to add the schedule).
6. If it only offers Deployment, let it create everything (you'll clean up in step 3)

## 2. Watch the build complete

- **Builds** → **BuildConfigs** → `python-cron-test` → confirm a Build kicks off automatically
- Watch **Logs** until it's **Complete**
- **Builds** → **Image Streams** → `python-cron-test` → confirm `latest` tag has an image

## 3. Recreate the CronJob (if not created directly in step 1)

Use the same YAML as before, since the internal image path will be identical:

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: python-cron-test
  namespace: ganeshgg-dev
  labels:
    app: python-cron-test
    app.kubernetes.io/part-of: python1-nightly
spec:
  schedule: "0 2 * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 3
  jobTemplate:
    spec:
      backoffLimit: 2
      template:
        metadata:
          labels:
            app: python-cron-test
        spec:
          restartPolicy: OnFailure
          containers:
            - name: python-cron-test
              image: 'image-registry.openshift-image-registry.svc:5000/ganeshgg-dev/python-cron-test:latest'
              imagePullPolicy: Always
```

**Workloads** → **CronJobs** → **Create CronJob** → YAML view → paste this → **Create**

## 4. This time, delete the Deployment safely (if one got created)

Instead of using the Topology node's context menu, go directly to the resource list:

- **Workloads** → **Deployments** (left sidebar, not Topology)
- Find `python-cron-test` in the list
- Click the **⋮** next to it → **Delete Deployment**

This deletes only that one resource by name — it won't cascade to anything sharing the same app label, unlike Topology's "Delete Application" grouping action.

## 5. Validate again

1. **Builds** → **Image Streams** → confirm `latest` tag is present
2. **Workloads** → **CronJobs** → confirm schedule/image look right
3. **Actions** → **Start Job** to trigger a manual test run
4. **Workloads** → **Jobs** → find the new job → **Pods** → **Logs** to confirm it actually ran successfully this time

Let me know what you see in the BuildConfigs/Image Streams lists after the re-import, and I can help troubleshoot from there.
