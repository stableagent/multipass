(how-to-guides-manage-instances-launch-customized-instances-with-multipass-and-cloud-init)=
# راه‌اندازی نمونه‌های سفارشی با مالتی‌پاس و کلود-اینیت

می‌توانید با استفاده از دستور `launch` در کنار یک فایل YAML سفارشی `cloud-init` و یک بررسی سلامت اختیاری پس از راه‌اندازی، نمونه‌هایی با محیط یا پیکربندی سفارشی را راه‌اندازی کنید تا مطمئن شوید همه‌چیز به درستی کار می‌کند.

در ادامه برخی از نمونه‌های رایج استفاده از `cloud-init` با مالتی‌پاس برای ایجاد نمونه‌های سفارشی آورده شده است. فایل `cloud-init` توسط تیم مالتی‌پاس فراهم شده است، اما کاربران در ایجاد و استفاده از پیکربندی‌های شخصی `cloud-init` خود آزادند.

## 📦 anbox-cloud-appliance

راه‌اندازی با:
```{code-block} text
multipass launch \
  --name anbox-cloud-appliance \
  --cpus 4 \
  --memory 4G \
  --disk 50G \
  --timeout 900 \
  --cloud-init https://raw.githubusercontent.com/canonical/multipass/refs/heads/main/data/cloud-init-yaml/cloud-init-anbox.yaml
```

## ⚙️ charm-dev

راه‌اندازی با:

```{code-block} text
multipass launch 24.04 \
  --name charm-dev \
  --cpus 2 \
  --memory 4G \
  --disk 50G \
  --timeout 1800 \
  --cloud-init https://raw.githubusercontent.com/canonical/multipass/refs/heads/main/data/cloud-init-yaml/cloud-init-charm-dev.yaml
```

بررسی سلامت:

```{code-block} text
multipass exec charm-dev -- bash -c "
 set -e
 charmcraft version
 mkdir -p hello-world
 cd hello-world
 charmcraft init
 charmcraft pack
"
```

## 🐳 docker

راه‌اندازی با:

```{code-block} text
multipass launch 24.04 \
  --name docker \
  --cpus 2 \
  --memory 4G \
  --disk 40G \
  --cloud-init https://raw.githubusercontent.com/canonical/multipass/refs/heads/main/data/cloud-init-yaml/cloud-init-docker.yaml
```

بررسی سلامت:

```{code-block} text
multipass exec docker -- bash -c "docker run hello-world"
```

همچنین می‌توانید به صورت اختیاری نام‌های مستعار (Aliases) اضافه کنید:

```{code-block} text
multipass prefer docker
multipass alias docker:docker docker
multipass alias docker:docker-compose docker-compose
multipass prefer default
multipass aliases
```

> همچنین ببینید: [`نحوه استفاده از نام‌های مستعار دستورات`](how-to-guides-manage-instances-use-instance-command-aliases)

## 🎞️ jellyfin

راه‌اندازی با:

```{code-block} text
multipass launch 22.04 \
  --name jellyfin \
  --cpus 2 \
  --memory 4G \
  --disk 40G \
  --cloud-init https://raw.githubusercontent.com/canonical/multipass/refs/heads/main/data/cloud-init-yaml/cloud-init-jellyfin.yaml
```

## ☸️ minikube

راه‌اندازی با:

```{code-block} text
multipass launch \
  --name minikube \
  --cpus 2 \
  --memory 4G \
  --disk 40G \
  --timeout 1800 \
  --cloud-init https://raw.githubusercontent.com/canonical/multipass/refs/heads/main/data/cloud-init-yaml/cloud-init-minikube.yaml
```

بررسی سلامت:

```{code-block} text
multipass exec minikube -- bash -c "set -e
  minikube status
  kubectl cluster-info"
```

## 🤖 ros2-humble

راه‌اندازی با:

```{code-block} text
multipass launch 22.04 \
  --name ros2-humble \
  --cpus 2 \
  --memory 4G \
  --disk 40G \
  --timeout 1800 \
  --cloud-init https://raw.githubusercontent.com/canonical/multipass/refs/heads/main/data/cloud-init-yaml/cloud-init-ros2-humble.yaml
```

بررسی سلامت:

```{code-block} text
multipass exec ros2-humble -- bash -c "
  set -e

  colcon --help
  rosdep --version
  ls /etc/ros/rosdep/sources.list.d/20-default.list
  ls /home/ubuntu/.ros/rosdep/sources.cache

  ls /opt/ros/humble
"
```

## 🤖 ros2-jazzy

راه‌اندازی با:

```{code-block} text
multipass launch 24.04 \
  --name ros2-jazzy \
  --cpus 2 \
  --memory 4G \
  --disk 40G \
  --timeout 1800 \
  --cloud-init https://raw.githubusercontent.com/canonical/multipass/refs/heads/main/data/cloud-init-yaml/cloud-init-ros2-jazzy.yaml
```

بررسی سلامت:

```{code-block} text
multipass exec ros2-jazzy -- bash -c "
  set -e

  colcon --help
  rosdep --version
  ls /etc/ros/rosdep/sources.list.d/20-default.list
  ls /home/ubuntu/.ros/rosdep/sources.cache

  ls /opt/ros/jazzy
"
```
