output "vm_name" {
  value = google_compute_instance.vm_instance.name
}

output "vm_zone" {
  value = google_compute_instance.vm_instance.zone
}

output "vm_internal_ip" {
  value = google_compute_instance.vm_instance.network_interface[0].network_ip
}

output "bucket_url" {
  value = google_storage_bucket.terraform-lab-bucket.url
}