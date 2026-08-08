variable "service_name" {
  type        = string
  description = "Name of the service"
}

variable "ami" {
  type        = string
  description = "AMI ID"
}

variable "instance_type" {
  type        = string
  description = "EC2 instance type"
}

variable "subnet_id" {
  type        = string
  description = "Existing subnet ID"
}

variable "security_group_ids" {
  type        = list(string)
  description = "Existing security groups"
}

variable "environment" {
  type        = string
  description = "Deployment environment"
}

variable "tags" {
  type        = map(string)
  description = "Resource tags"
  default     = {}
}